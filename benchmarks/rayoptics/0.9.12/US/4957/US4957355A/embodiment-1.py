"""Wide-angle lens, 13 elements, 20.442 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d19, d23
    1: (1e10, 3.623, 37.981),
    2: (190.032, 1.252, 40.406),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    21: (0.0, 3.994e-05, -4.918e-08, 1.319e-09, -7.495e-12),
}  # fmt: skip


def rows(d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (37.995, 5.0, 1.5186),  # 1
        (95.859, 0.1, None),
        (23.281, 1.4, 1.80458),
        (10.195, 5.0, None),
        (36.935, 1.2, 1.713),  # 5
        (12.047, 3.2, None),
        (146.392, 3.2, 1.80458),
        (-56.052, 1.3, 1.7481),
        (10.566, 5.0, 1.6727),
        (-35.743, 0.1, None),  # 10
        (39.235, 3.3, 1.6727),
        (597.045, 1.5, None),
        (-36.762, 3.2, 1.58267),
        (-14.665, 2.6, None),
        (-32.15, 3.5, 1.77279),  # 15
        (-10.048, 1.1, 1.79504),
        (52.115, 1.0, None),
        (59.969, 3.0, 1.5186),
        (-20.708, d19, None),
        (-50.0, 1.2, 1.49108),  # 20
        (-50.0, 1.2, None),
        (-38.396, 4.0, 1.5186),
        (-17.634, d23, None),  # 23
    ]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_2"] = focus(lens)
print(json.dumps(out))

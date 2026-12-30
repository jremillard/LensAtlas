"""Camera lens, 8 elements, 18.3 mm, f/2.51. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.91  # no value depends on it

POSITIONS = {  # object distance, d8, d15
    1: (1e10, 2.72, 11.6),
    2: (200.0, 2.34, 13.29),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    12: (0.0, 1.702e-05, 8.936e-07, 0.0, 0.0, 0.0),
    13: (-2.424, 0.0001035, 1.196e-06, 1.421e-09, -1.023e-10, 3.055e-13),
}  # fmt: skip


def rows(d8, d15):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (32.7, 1.0, 1.603),  # 1
        (10.37, 4.7, None),
        (32.38, 2.0, 1.883),
        (433.33, 1.3, None),
        (-30.73, 0.8, 1.5927),  # 5
        (11.06, 4.0, 1.883),
        (-50.78, 2.1, None),
        (0.0, d8, None),
        (21.19, 4.0, 1.883),
        (-13.84, 0.8, 1.7174),  # 10
        (18.12, 4.0, None),
        (-9.92, 0.8, 1.9068),
        (-17.66, 0.1, None),
        (-1601.33, 5.5, 1.883),
        (-15.0, d15, None),  # 15
        (0.0, 2.5, 1.5168),
        (0.0, 0.439797, None),  # 17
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
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
print(json.dumps(out))

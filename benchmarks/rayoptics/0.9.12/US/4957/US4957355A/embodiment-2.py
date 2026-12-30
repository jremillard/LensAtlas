"""Wide-angle lens, 14 elements, 20.537 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d20, d25
    1: (1e10, 3.377, 38.596),
    2: (190.63, 1.041, 40.932),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    21: (0.0, -2.279e-05, 2.28e-09, -1.096e-09, 6.201e-12),
}  # fmt: skip


def rows(d20, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (40.684, 5.35, 1.48749),  # 1
        (134.136, 0.1, None),
        (25.122, 1.5, 1.79504),
        (10.858, 5.35, None),
        (38.293, 1.3, 1.67025),  # 5
        (12.48, 3.2, None),
        (251.347, 2.15, 1.80458),
        (-100.595, 0.55, None),
        (-375.019, 1.4, 1.7481),
        (13.494, 5.35, 1.6727),  # 10
        (-51.75, 0.1, None),
        (40.944, 3.5, 1.6727),
        (606.477, 1.1, None),
        (-26.965, 3.4, 1.59507),
        (-15.776, 2.7, None),  # 15
        (-37.264, 3.75, 1.78797),
        (-16.451, 1.2, 1.7847),
        (98.285, 1.05, None),
        (174.298, 3.2, 1.50137),
        (-19.483, d20, None),  # 20
        (-80.075, 1.8, 1.49108),
        (-80.074, 1.255, None),
        (-73.455, 6.0, 1.6968),
        (-14.371, 1.6, 1.71736),
        (-26.293, d25, None),  # 25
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

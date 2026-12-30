"""Zoom lens for a 35 mm camera, 7 elements, 42.02 to 72 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d14
    1: (28.3, 39.54),
    2: (12.7, 46.62),
    3: (1.0, 55.72),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12
    11: (5.45002, -1.58378e-06, -2.75146e-08, -1.87825e-07, -2.1065e-08, 1.51872e-12, 3.16137e-10, 4.99426e-11, 2.48801e-12, -7.8854e-13),
    12: (-34.6966, 1.36769e-05, -1.55368e-06, -4.89078e-08, 1.0005e-08, 1.04251e-09, -3.20831e-11, -1.62683e-11, -4.06183e-13, 6.63433e-13),
}  # fmt: skip


def rows(d4, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-2288.753, 1.6, 1.717),  # 1
        (26.014, 4.77, None),
        (30.391, 3.5, 1.71736),
        (63.33, d4, None),
        (27.284, 3.0, 1.60311),  # 5
        (-435.268, 0.2, None),
        (20.258, 3.0, 1.58913),
        (79.682, 3.0, None),
        (310.062, 5.99, 1.80518),
        (16.079, 4.06, None),  # 10
        (-68.43, 1.2, 1.67003),
        (-96.486, 0.5, None),
        (37.726, 2.5, 1.68893),
        (-673.486, d14, None),  # 14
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))

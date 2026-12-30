"""Zoom lens, 8 elements, 39.1 to 178 mm, f/4.12 to 9.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d16, d20
    1: (4.442, 7.4, 23.776, 6.811634),
    2: (19.863, 5.6, 10.154, 38.87266),
    3: (31.218, 1.9, 2.5, 88.36875),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -7.2513e-07, 2.7339e-09, -4.3931e-11, 2.0537e-13, -4.0923e-16),
    5: (0.0, 1.5645e-05, 9.0716e-08, -1.2069e-10, -1.8612e-12, -2.7882e-15),
    8: (0.0, 3.2037e-05, 1.2256e-07, 2.8467e-09, -1.2153e-11, -1.1544e-13),
    15: (0.0, 5.6687e-06, 6.7729e-07, -1.7843e-08, 2.0784e-10, -2.2445e-13),
    17: (0.0, -2.1161e-06, -9.6065e-08, 5.3593e-09, -2.346e-11, -1.0282e-14),
    18: (0.0, -1.5685e-05, -1.3645e-07, 2.2253e-09, 1.5154e-11, -1.3329e-13),
}  # fmt: skip


def rows(d4, d8, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (34.212, 1.6, 1.84666),  # 1
        (25.25, 0.7, None),
        (27.548, 5.0, 1.5168),
        (1260.906, d4, None),
        (-52.046, 1.4, 1.805),  # 5
        (13.245, 0.6, None),
        (13.812, 4.5, 1.78472),
        (120.877, d8, None),
        (0.0, 11.0, 1.5168),
        (0.0, 0.2, None),  # 10
        (0.0, 0.5, None),
        (24.346, 1.735, 1.84666),
        (14.575, 0.3, None),
        (14.881, 4.7, 1.51728),
        (-20.102, 0.2, None),  # 15
        (0.0, d16, None),
        (-44.759, 4.0, 1.84666),
        (-23.675, 3.6, None),
        (-14.62, 1.302, 1.67003),
        (125.845, d20, None),  # 20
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

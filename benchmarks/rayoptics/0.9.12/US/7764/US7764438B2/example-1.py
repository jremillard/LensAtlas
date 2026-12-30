"""Zoom lens, 8 elements, 6.52 to 31.49 mm, f/3.34 to 5.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.33  # no value depends on it

POSITIONS = {  # d3, d7, d14, d16
    1: (0.888, 9.594, 2.588, 3.97),
    2: (3.391, 7.371, 6.839, 2.889),
    3: (6.624, 5.056, 9.075, 2.921),
    4: (8.834, 3.198, 9.881, 3.487),
    5: (11.201, 1.53, 10.843, 2.806),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (0.0, 2.2229e-05, 3.2127e-08, -6.3446e-10, -1.3108e-11, 0.0, 0.0, 0.0),
    4: (0.089, 0.00049797, 8.9241e-06, -6.0901e-07, 9.7173e-09, 0.0, 0.0, 0.0),
    5: (-0.406, -0.00016514, 8.136e-05, -4.7494e-06, 1.0945e-07, 0.0, 0.0, 0.0),
    9: (-0.227, -0.0012046, -4.7553e-06, 1.2824e-05, -2.2331e-07, 0.0, 0.0, 0.0),
    10: (0.0, 0.00056789, -7.2183e-06, 1.3519e-05, 0.0, 0.0, 0.0, 0.0),
    15: (-1.49, 0.0001552, 1.4121e-06, -1.0253e-12, -2.3942e-09, 1.7531e-11, 2.0196e-11, -7.59938e-13),
}  # fmt: skip


def rows(d3, d7, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (17.547, 0.806, 1.84666),  # 1
        (12.113, 3.328, 1.58313),
        (-51.993, d3, None),
        (-12.716, 0.903, 1.8061),
        (4.886, 0.799, None),  # 5
        (6.865, 2.07, 1.92286),
        (15.092, d7, None),
        (0.0, 0.1, None),
        (4.875, 1.603, 1.51633),
        (-10.936, 0.1, None),  # 10
        (7.923, 2.002, 1.7725),
        (-5.497, 0.396, 1.7495),
        (3.424, 0.809, None),
        (0.0, d14, None),
        (23.383, 1.873, 1.7433),  # 15
        (-26.955, d16, None),
        (0.0, 0.4, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.37, None),  # 20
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))

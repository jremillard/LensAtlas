"""Zoom lens, 9 elements, 6.62 to 31.73 mm, f/3.41 to 5.02. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.33  # no value depends on it

POSITIONS = {  # d2, d7, d11, d14, d16
    1: (0.57, 11.02, 0.4, 3.33, 4.05),
    2: (5.04, 6.0, 2.6, 6.79, 3.45),
    3: (9.51, 0.43, 0.22, 11.99, 2.87),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.82405e-05, -2.53266e-07, 0.0, 0.0),
    2: (0.0, 6.18637e-06, -6.21578e-08, 0.0, 0.0),
    3: (0.0, 0.000372444, -4.17444e-06, 8.99176e-08, -1.56083e-09),
    4: (-1.57, 0.000505344, 1.07045e-05, 8.83402e-09, 8.19063e-09),
    9: (-0.939, 0.000747118, 1.87059e-05, -5.14211e-07, -8.51175e-08),
    11: (0.0, 0.00147264, 4.2895e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d7, d11, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (13.726, 3.17, 1.497),  # 1
        (-85.837, d2, None),
        (-38.043, 0.8, 1.8061),
        (9.226, 2.19, None),
        (-9.23, 0.7, 1.58913),  # 5
        (25.936, 1.48, 1.92286),
        (-36.175, d7, None),
        (0.0, 0.37, None),
        (7.8, 2.22, 1.77377),
        (-6.8, 0.61, 1.68893),  # 10
        (20.47, d11, None),
        (5.311, 2.07, 1.883),
        (-1158.189, 0.51, 2.00069),
        (4.141, d14, None),
        (30.007, 2.35, 1.80518),  # 15
        (-14.743, d16, None),
        (0.0, 0.5, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.6, None),  # 20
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

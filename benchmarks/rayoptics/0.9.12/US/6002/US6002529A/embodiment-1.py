"""Zoom lens, 8 elements, 39 to 147 mm, f/4.08 to 9.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d13, d17
    1: (2.743, 12.135, 19.929, 9.001201),
    2: (14.186, 11.253, 9.362, 35.46112),
    3: (28.805, 3.5, 2.5, 64.40604),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 1.3363144e-06, 2.1696985e-09, 4.1553071e-11, -3.4709861e-13, 9.4512789e-16),
    5: (0.0, 3.1911422e-05, -3.1686841e-07, 3.2534964e-10, 1.9379817e-11, -8.9500114e-14),
    6: (0.0, 4.8478486e-05, -1.3860097e-07, -1.3541664e-09, -1.0651014e-11, 8.3922453e-13),
    8: (0.0, -2.966202e-07, -1.2655499e-07, 4.335531e-09, -3.3582316e-11, -3.1881976e-13),
    13: (0.0, 1.9979329e-05, -1.3203504e-07, -2.0524511e-09, 1.4136961e-10, -1.5575803e-12),
    14: (0.0, 1.4324767e-05, -3.5542636e-07, 8.9405268e-09, -5.0060441e-11, 7.0672191e-14),
    15: (0.0, -2.1286721e-05, -9.6822952e-08, 1.278183e-09, 2.4307208e-11, -1.6466888e-13),
}  # fmt: skip


def rows(d4, d8, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (39.567, 1.6, 1.84666),  # 1
        (28.745, 0.5, None),
        (23.831, 5.0, 1.5168),
        (236.319, d4, None),
        (-110.352, 1.4, 1.7545),  # 5
        (13.192, 0.7, None),
        (13.699, 4.1, 1.7552),
        (35.482, d8, None),
        (0.0, 2.0, None),
        (21.684, 1.735, 1.84666),  # 10
        (13.536, 0.5, None),
        (14.715, 4.7, 1.5817),
        (-22.129, d13, None),
        (-31.093, 3.7, 1.84666),
        (-21.416, 3.3, None),  # 15
        (-13.53, 1.302, 1.7545),
        (-85.253, d17, None),  # 17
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

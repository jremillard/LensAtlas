"""Zoom lens, 5 elements, 3.4 to 10 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.17  # no value depends on it

POSITIONS = {  # d2, d6, d7, d11, d16
    1: (0.8, 15.8184, 5.2207, 2.0878, 0.992661),
    2: (9.5435, 7.0749, 3.9766, 3.3319, 0.992605),
    3: (14.8684, 1.75, 1.75, 5.5585, 0.992506),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -0.00032937, -3.0442e-06, -2.266e-07, -2.1155e-09, -2.248e-10),
    8: (0.0, -0.00098685, -3.195e-05, -1.7116e-06, 8.3682e-07, -3.2465e-08),
    9: (0.0, 0.0029144, -0.00010956, -8.7201e-07, 1.9909e-06, -4.501e-09),
}  # fmt: skip


def rows(d2, d6, d7, d11, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (61.1017, 2.2, 1.60311),  # 1
        (-282.226, d2, None),
        (15.8672, 0.8, 1.7725),
        (4.3492, 4.43, None),
        (-15.8348, 2.47, 1.80518),  # 5
        (-14.0815, d6, None),
        (0.0, d7, None),
        (4.6922, 3.6, 1.6779),
        (-8.1322, 0.15, None),
        (13.9633, 0.7, 1.84666),  # 10
        (3.7871, d11, None),
        (0.0, 2.9, 1.51633),
        (0.0, 1.6, 1.617),
        (0.0, 1.0, None),
        (0.0, 0.75, 1.51633),  # 15
        (0.0, d16, None),  # 16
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

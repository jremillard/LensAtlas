"""Zoom lens, 17 elements, 7.26 to 74.75 mm, f/2.8 to 3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.36  # no value depends on it

POSITIONS = {  # d6, d14, d17, d22, d25, d30
    1: (1.51813, 43.62221, 19.3497, 2.58148, 8.6749, 4.28215),
    2: (10.76717, 20.67892, 13.11504, 8.81614, 7.4344, 5.52265),
    3: (29.8451, 10.31138, 9.54525, 12.38593, 5.56358, 7.39346),
    4: (47.35892, 5.77694, 5.96595, 15.96522, 5.04338, 7.91366),
    5: (58.73695, 1.73681, 0.99829, 20.93289, 5.18729, 7.76975),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.0, 1.7476e-05, 1.7656e-08, 2.5483e-11),
    18: (0.0, -7.2819e-06, 1.549e-08, -1.0251e-10),
    26: (0.0, -1.2862e-05, -1.1215e-08, 2.6887e-11),
}  # fmt: skip


def rows(d6, d14, d17, d22, d25, d30):
    """Surfaces 1 to 36: radius (0 is flat), thickness, index."""
    return [
        (154.0084, 2.6, 1.84666),  # 1
        (85.1308, 0.2, None),
        (89.0506, 6.8812, 1.497),
        (-500.664, 0.2, None),
        (71.0865, 4.9871, 1.6968),  # 5
        (321.2628, d6, None),
        (-1661.3349, 1.7, 1.7725),
        (18.095, 8.8337, None),
        (-62.2296, 0.2, 1.53508),
        (-129.5877, 1.3, 1.7725),  # 10
        (1178.5652, 3.1344, None),
        (-33.4282, 1.179, 1.48749),
        (90.9167, 4.3569, 1.84666),
        (-65.502, d14, None),
        (0.0, 2.6661, None),  # 15
        (-14.4489, 0.9955, 1.7725),
        (-16.4057, d17, None),
        (29.3239, 5.305, 1.8061),
        (422.7477, 0.4857, None),
        (93.3084, 1.0357, 1.69895),  # 20
        (16.2156, 5.2656, 1.497),
        (-38.2018, d22, None),
        (-65.0932, 0.9, 1.51633),
        (13.7958, 2.9478, 1.84666),
        (19.9898, d25, None),  # 25
        (26.7797, 4.1503, 1.497),
        (-33.3863, 0.15, None),
        (66.7328, 4.3835, 1.618),
        (-18.3728, 1.0, 1.80518),
        (-118.1096, d30, None),  # 30
        (0.0, 16.0, 1.51633),
        (0.0, 1.0, None),
        (0.0, 2.6, 1.54771),
        (0.0, 1.0, None),
        (0.0, 0.75, 1.51633),  # 35
        (0.0, 1.24, None),  # 36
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

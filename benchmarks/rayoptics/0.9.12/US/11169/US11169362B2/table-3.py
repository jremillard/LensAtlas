"""Miniature camera lens, 7 elements, 4.13 mm, f/1.59. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.8667, -0.043215, 0.019031, -0.094746, 0.1874, -0.26846, 0.24677, -0.13393, 0.038946, -0.0046882),
    2: (-7.8554, 0.032628, -0.24697, 0.2446, 0.048567, -0.32681, 0.35007, -0.19692, 0.059488, -0.0075741),
    3: (-1.3536, -0.10505, 0.075819, -0.28183, 0.86046, -1.2611, 1.0988, -0.59118, 0.18213, -0.024554),
    4: (78.4827, -0.13017, 0.37241, -0.76504, 0.96229, -0.59092, -0.012401, 0.2582, -0.14736, 0.027097),
    5: (37.399, -0.16847, 0.42426, -0.87464, 1.2568, -1.09, 0.45926, 0.019815, -0.093085, 0.024313),
    6: (0.4118, -0.043171, 0.040929, 0.22264, -0.97346, 2.1131, -2.7079, 2.0657, -0.85669, 0.14842),
    7: (-94.8868, -0.073324, 0.19065, -1.1478, 3.4785, -6.5943, 7.9146, -5.8711, 2.4757, -0.45247),
    8: (-98.9186, -0.24126, 0.93508, -3.9576, 9.9095, -15.513, 15.17, -9.0107, 2.9865, -0.42492),
    9: (44.2284, -0.31232, 1.0592, -4.1768, 10.351, -15.853, 15.032, -8.6294, 2.7589, -0.37901),
    10: (69.264, -0.18932, 0.27994, -1.1192, 2.5484, -3.2594, 2.4787, -1.123, 0.28062, -0.029742),
    11: (21.4068, 0.025521, -0.17261, -0.01813, 0.12834, -0.024238, -0.075539, 0.057594, -0.015882, 0.0015526),
    12: (-7.6624, 0.10548, -0.1838, 0.01597, 0.089025, -0.056229, 0.014402, -0.0015232, 5.4075e-06, 7.213e-06),
    13: (-1.5289, -0.10153, -0.16324, 0.22658, -0.11069, 0.028684, -0.0042057, 0.00032511, -9.2559e-06, -1.2495e-07),
    14: (-6.0613, -0.2272, 0.17315, -0.095288, 0.03961, -0.012144, 0.002575, -0.00035105, 2.7426e-05, -9.2627e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8945, 0.3102, 1.54),  # 1
    (1.5567, 0.0422, None),
    (1.5169, 0.8458, 1.55),
    (-21.054, 0.0308, None),
    (13.0002, 0.3, 1.67),  # 5
    (3.2809, 0.3267, None),
    (29.189, 0.3359, 1.55),
    (18.3088, 0.0746, None),
    (12.3091, 0.3423, 1.67),
    (12.2604, 0.214, None),  # 10
    (9.9145, 0.5727, 1.55),
    (-1.7852, 0.3184, None),
    (-3.0419, 0.3, 1.54),
    (1.7527, 0.6045, None),
    (0.0, 0.21, 1.52),  # 15
    (0.0, 0.163, None),  # 16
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))

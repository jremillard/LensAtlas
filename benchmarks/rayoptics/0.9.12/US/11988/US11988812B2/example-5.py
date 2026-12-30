"""Miniature camera lens, 8 elements, 3.63 mm, f/1.53. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.652, -0.00615, 0.0187, -0.11871, 0.3881, -0.70319, 0.75897, -0.48662, 0.17199, -0.02601),
    2: (8.1933, -0.02165, -0.07984, 0.37454, -1.079, 1.9769, -2.2893, 1.6198, -0.63924, 0.10736),
    3: (-80.0, -0.03706, -0.1072, 0.23142, -0.35295, 0.54897, -0.73799, 0.6574, -0.32317, 0.065785),
    4: (99.0, -0.05847, -0.15489, 0.38843, -0.44891, 0.26099, -0.02614, -0.05489, 0.028148, -0.00405),
    5: (0.1315, -0.16648, -0.15247, 0.29577, -0.2948, 0.1667, -0.06149, 0.028818, -0.0149, 0.002703),
    6: (-0.2883, -0.10968, -0.1113, 0.2449, -0.28117, 0.22376, -0.13938, 0.066996, -0.02039, 0.002738),
    7: (-3.8037, 0.012204, -0.01476, 0.041287, -0.07604, 0.085026, -0.07501, 0.043623, -0.01339, 0.001618),
    8: (0.0422, 0.002914, 0.054034, -0.09393, 0.11013, -0.0898, 0.051377, -0.02025, 0.004996, -0.00057),
    9: (-4.4117, -0.04457, 0.088816, -0.1339, 0.13033, -0.08785, 0.04111, -0.01221, 0.001985, -0.00013),
    10: (-29.7669, -0.10827, 0.097561, -0.09607, 0.055708, -0.01106, -0.00691, 0.005591, -0.00158, 0.000166),
    11: (0.2537, -0.13522, 0.042885, -0.0595, 0.068163, -0.0486, 0.021487, -0.00606, 0.001027, -7.9e-05),
    12: (0.0248, -0.08648, -0.02028, 0.021786, -0.00284, -0.00423, 0.002147, -0.0004, 2.85e-05, -3.3e-07),
    13: (-0.313, -0.01098, 0.014281, -0.03231, 0.013037, -0.00076, -0.00174, 0.000859, -0.00018, 1.48e-05),
    14: (-74.446, 0.040983, 0.009954, -0.02971, 0.016855, -0.00486, 0.000802, -7.6e-05, 3.86e-06, -8e-08),
    15: (-0.0042, -0.07194, 0.031624, 0.008924, -0.00751, 0.001925, -0.00026, 2.01e-05, -8.4e-07, 1.49e-08),
    16: (-14.3123, -0.04928, 0.011126, 0.003224, -0.00261, 0.000699, -0.0001, 8.72e-06, -4e-07, 7.88e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.3902, 0.4721, 1.59),  # 1
    (5.5195, 0.191, None),
    (318.5632, 0.2, 1.49),
    (100.0, 0.1132, None),
    (3.2866, 0.2123, 1.76),  # 5
    (2.48, 0.2591, None),
    (-18.3338, 0.7587, 1.62),
    (-1.835, 0.1, None),
    (-4.9485, 0.2217, 1.69),
    (-11.1093, 0.1, None),  # 10
    (2.1433, 0.2, 1.7),
    (2.0819, 0.7856, None),
    (5.224, 0.3788, 1.55),
    (-100.0, 0.5195, None),
    (-3.7313, 0.2, 1.65),  # 15
    (3.3826, 0.205, None),
    (0.0, 0.2, 1.52),
    (0.0, 0.0811, None),  # 18
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[12]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[14]
out["f_element8"] = focal_length(build([(radius, thickness, index), (ROWS[15][0], 0.0, None)], first=15))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
print(json.dumps(out))

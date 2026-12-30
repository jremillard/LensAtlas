"""Miniature camera lens, 8 elements, 3.97 mm, f/1.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.6214, -0.00551, 0.017713, -0.1211, 0.38873, -0.70248, 0.75835, -0.48662, 0.17199, -0.02601),
    2: (10.4372, -0.01988, -0.0226, 0.09173, -0.26511, 0.46069, -0.45526, 0.24173, -0.05512, 0.001127),
    3: (80.0, -0.00454, -0.09002, 0.085036, 0.11601, -0.52343, 0.85097, -0.73861, 0.33814, -0.06423),
    4: (-99.0, -0.07792, -0.155, 0.3872, -0.44976, 0.26051, -0.02632, -0.05489, 0.028148, -0.00405),
    5: (-0.1902, -0.14636, -0.19628, 0.40772, -0.68546, 1.0235, -1.1699, 0.85216, -0.34005, 0.056217),
    6: (-0.0501, -0.06174, -0.16483, 0.26337, -0.27087, 0.22747, -0.1725, 0.099018, -0.03273, 0.004473),
    7: (-31.4834, 0.014159, -0.01578, 0.035973, -0.08599, 0.1342, -0.12892, 0.069457, -0.01909, 0.002082),
    8: (0.029, 0.002879, 0.039895, -0.06221, 0.058793, -0.02765, 0.007142, -0.00266, 0.001279, -0.00024),
    9: (-11.3876, -0.03607, 0.045403, -0.05169, 0.030393, 0.006779, -0.01995, 0.011523, -0.00298, 0.000298),
    10: (-31.318, -0.12501, 0.11217, -0.07834, 0.012053, 0.033162, -0.032, 0.013581, -0.00289, 0.000249),
    11: (0.9408, -0.14382, 0.030134, -0.01748, 0.012321, -0.00432, -0.00014, 0.000201, 5.52e-05, -1.7e-05),
    12: (0.0077, -0.10751, -0.01136, 0.023124, -0.00576, -0.00411, 0.0033, -0.00102, 0.000155, -9.7e-06),
    13: (70.6043, 0.014623, 0.005212, -0.03337, 0.030338, -0.018, 0.007017, -0.00165, 0.000206, -1.1e-05),
    14: (80.0, -0.00195, 0.007988, -0.00643, 0.00299, -0.00079, 0.000108, -6.2e-06, -8.2e-10, 9.42e-09),
    15: (2.9972, -0.08397, 0.034547, 0.008183, -0.00754, 0.001965, -0.00027, 2.08e-05, -8.7e-07, 1.56e-08),
    16: (-6.1808, -0.0505, 0.018666, -0.0049, 0.001118, -0.00022, 3.05e-05, -2.7e-06, 1.28e-07, -2.6e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.516, 0.4944, 1.59),  # 1
    (5.9328, 0.2277, None),
    (-19.1754, 0.2, 1.49),
    (-31.7799, 0.1, None),
    (3.353, 0.2603, 1.76),  # 5
    (3.0318, 0.3488, None),
    (-10.0113, 0.7152, 1.62),
    (-1.8157, 0.1092, None),
    (-4.5905, 0.5713, 1.69),
    (-3.7468, 0.1, None),  # 10
    (3.5601, 0.2452, 1.7),
    (2.1585, 0.7701, None),
    (-26.288, 0.3621, 1.55),
    (86.7577, 0.3365, None),
    (-6.7405, 0.4264, 1.65),  # 15
    (4.6124, 0.1004, None),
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

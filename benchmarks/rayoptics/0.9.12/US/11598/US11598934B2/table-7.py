"""Miniature camera lens, 7 elements, 6.65 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.33  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0533, 0.000217, 0.003663, -0.0055, 0.005718, -0.0037488, 0.001532, -0.00038, 5.16e-05, -3.1531e-06),
    2: (-21.2127, -0.01167, 0.005293, 0.008154, -0.01664, 0.015401, -0.0087, 0.003, -0.00057, 4.6068e-05),
    3: (30.8471, -0.01634, 0.018639, -0.00614, 0.000686, -0.00085322, 0.001526, -0.00086, 0.000224, -2.2691e-05),
    4: (4.8259, -0.00188, 0.012876, -0.00051, -0.01101, 0.01685, -0.0139, 0.007059, -0.002, 0.00024541),
    5: (-63.3918, -0.02068, 0.006427, -0.00179, -0.01669, 0.034031, -0.03304, 0.017728, -0.005, 0.00057795),
    6: (-82.779, -0.02696, 0.016263, -0.01317, 0.002139, 0.010387, -0.01257, 0.006923, -0.00188, 0.00020141),
    7: (-96.1486, -0.03469, 0.00607, 0.01012, -0.03172, 0.03822, -0.02538, 0.009716, -0.00198, 0.00016494),
    8: (84.6167, -0.03066, 0.011282, -0.01774, 0.01921, -0.014952, 0.00767, -0.00243, 0.000428, -3.1736e-05),
    9: (-14.4198, -0.03763, 0.002374, 0.004891, -0.00447, 0.0012266, 4.08e-05, -9.6e-05, 1.99e-05, -1.3309e-06),
    10: (-28.7632, -0.04812, 0.003634, 0.004891, -0.00344, 0.001041, -0.00016, 1.18e-05, -3.3e-07, -1.7683e-09),
    11: (0.0671, -0.01358, -0.01179, 0.00554, -0.0017, 0.00031843, -3.5e-05, 2.17e-06, -7.3e-08, 1.0091e-09),
    12: (99.0, 0.019937, -0.01703, 0.005113, -0.00106, 0.00015601, -1.5e-05, 8.67e-07, -2.8e-08, 3.7167e-10),
    13: (-1.4836, -0.01839, -0.001, 0.001691, -0.00032, 3.0785e-05, -1.7e-06, 5.83e-08, -1.1e-09, 8.8962e-12),
    14: (-25.2182, -0.02664, 0.003898, -0.00012, -4.1e-05, 6.3909e-06, -4.5e-07, 1.78e-08, -3.7e-10, 3.2448e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.3243, 0.9284, 1.55),  # 1
    (9.0273, 0.0888, None),
    (13.5085, 0.31, 1.68),
    (5.5687, 0.3603, None),
    (37.1559, 0.31, 1.68),  # 5
    (28.5223, 0.177, None),
    (21.3799, 0.46, 1.55),
    (283.5504, 0.6414, None),
    (17.7427, 0.48, 1.57),
    (12.2459, 0.5226, None),  # 10
    (4.5336, 0.7705, 1.55),
    (-70.1796, 0.8514, None),
    (-2.9548, 0.61, 1.54),
    (11.2339, 0.2941, None),
    (0.0, 0.21, 1.52),  # 15
    (0.0, 0.4656, None),  # 16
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

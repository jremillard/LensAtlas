"""Miniature camera lens, 6 elements, 3.94 mm, f/1.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0166, 0.00040657, -0.012589, 0.08943, -0.2921, 0.55053, -0.63938, 0.44786, -0.17402, 0.028531),
    2: (-65.0737, -0.096389, 0.39074, -0.89604, 1.3437, -1.2282, 0.46501, 0.21263, -0.27965, 0.080678),
    4: (-6.1698, -0.16962, 0.53935, -0.83008, 0.013253, 3.4487, -8.4352, 10.096, -6.2503, 1.6011),
    5: (-1.6122, -0.090003, 0.26729, -0.067959, -1.8274, 7.9094, -17.873, 24.274, -18.741, 6.4064),
    6: (-59.8733, -0.091496, -0.090206, 1.0147, -7.2476, 28.319, -66.557, 92.879, -71.099, 23.08),
    7: (79.1715, -0.11343, -0.12355, 0.79419, -3.2057, 7.3541, -10.666, 9.6781, -5.0021, 1.1285),
    8: (-5.985, -0.22606, 0.12239, -0.49908, 1.9051, -4.4708, 5.975, -4.4389, 1.7377, -0.2879),
    9: (16.9439, -0.21173, 0.12033, -0.31758, 0.91787, -1.5389, 1.4941, -0.81649, 0.23262, -0.026901),
    10: (-99.0, -0.056048, 0.015845, -0.31808, 0.83488, -1.088, 0.82906, -0.37901, 0.096085, -0.010298),
    11: (-6.8731, -0.12485, 0.20638, -0.41609, 0.53415, -0.38804, 0.16554, -0.041503, 0.005685, -0.00032927),
    12: (-3.2306, -0.15715, 0.0021407, 0.087017, -0.055066, 0.017066, -0.0031053, 0.00033834, -2.051e-05, 5.33e-07),
    13: (-10.3462, -0.15745, 0.11302, -0.062577, 0.024509, -0.0066724, 0.0012148, -0.00014045, 9.3591e-06, -2.7447e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.5636, 0.7772, 1.55),  # 1
    (12.9472, 0.1405, None),
    (0.0, -0.0876, None),
    (4.6976, 0.2, 1.67),
    (2.3019, 0.2808, None),  # 5
    (21.1409, 0.4024, 1.55),
    (-39.1077, 0.2222, None),
    (-11.9527, 0.3, 1.67),
    (-35.4622, 0.2643, None),
    (2686.6206, 0.6642, 1.55),  # 10
    (-1.2232, 0.2411, None),
    (-3.1043, 0.3165, 1.54),
    (1.4485, 0.2363, None),
    (0.0, 0.1093, 1.52),
    (0.0, 0.6238, None),  # 15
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

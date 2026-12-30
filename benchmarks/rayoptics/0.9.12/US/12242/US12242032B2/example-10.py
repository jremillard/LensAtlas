"""Miniature camera lens, 7 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.7464, 0.01386, 0.03443, -0.0749, 0.10292, -0.0706, 0.01727, 0.00423, -0.0023, 0.0),
    2: (36.6688, -0.0823, 0.19496, -0.3067, 0.36336, -0.323, 0.19024, -0.0632, 0.00855, 0.0),
    3: (-1.3559, -0.1603, 0.33047, -0.4059, 0.33245, -0.1787, 0.06728, -0.0166, 0.00178, 0.0),
    4: (-0.4109, -0.0907, 0.14443, 0.1155, -0.7969, 1.50089, -1.4406, 0.72187, -0.147, 0.0),
    5: (0.0, -0.0739, 0.04629, -0.1203, 0.11651, -0.0578, -0.0089, 0.02328, -0.0057, 0.0),
    6: (0.0, -0.0932, 0.00341, 0.05212, -0.1827, 0.24566, -0.2173, 0.11261, -0.0241, 0.0),
    7: (25.1476, -0.1235, -0.1887, 0.37626, -0.554, 0.67306, -0.5796, 0.27819, -0.0538, 0.0),
    8: (-99.0, -9e-05, -0.3274, 0.35885, -0.3195, 0.34506, -0.2608, 0.09954, -0.0144, 0.0),
    9: (-70.894, 0.02055, 0.04825, -0.5284, 0.75832, -0.4915, 0.16359, -0.0271, 0.00175, 0.0),
    10: (2.28319, 0.17594, -0.3448, 0.22829, -0.0716, 0.01095, -0.0007, -4e-06, 1.4e-06, 0.0),
    11: (-99.0, 0.11875, -0.2169, 0.16747, -0.0871, 0.02755, -0.0049, 0.00045, -2e-05, 0.0),
    12: (-3.3067, 0.16436, -0.1849, 0.1159, -0.049, 0.01383, -0.0024, 0.00023, -9e-06, 0.0),
    13: (-2.4772, -0.1026, -0.0482, 0.07401, -0.0308, 0.00666, -0.0008, 5.5e-05, -2e-06, 0.0),
    14: (-1.1028, -0.2935, 0.20325, -0.1127, 0.04574, -0.0129, 0.0024, -0.0003, 1.8e-05, -5e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.732331, 0.731243, 1.546),  # 1
    (12.53699, 0.070023, None),
    (5.589296, 0.2, 1.667),
    (2.573966, 0.39715, None),
    (8.065523, 0.384736, 1.546),  # 5
    (7.836681, 0.192591, None),
    (6.687158, 0.244226, 1.546),
    (30.32847, 0.271297, None),
    (-3.28742, 0.24968, 1.667),
    (-4.51593, 0.138845, None),  # 10
    (5.679879, 0.519865, 1.546),
    (-1.89003, 0.316634, None),
    (-3.93255, 0.3, 1.546),
    (1.741826, 0.193709, None),
    (0.0, 0.11, 1.518),  # 15
    (0.0, 0.78, None),  # 16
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))

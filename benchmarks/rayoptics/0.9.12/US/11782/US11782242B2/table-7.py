"""Miniature camera lens, 8 elements, 6.67 mm, f/1.73. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.33  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0025, 0.00058723, -0.0001787, 0.00027986, -0.00014529, 1.7595e-05, 1.6191e-05, -7.9781e-06, 1.3621e-06, -8.3281e-08),
    2: (3.9278, -0.0065663, 0.0032758, -0.00014057, -0.0014727, 0.0014472, -0.00073809, 0.0002172, -3.4754e-05, 2.3471e-06),
    3: (0.4606, -0.026468, 0.012743, -0.0029436, -0.00096453, 0.0014068, -0.00075368, 0.00023574, -4.1644e-05, 3.2253e-06),
    4: (0.1076, -0.020497, 0.01158, -0.002371, -0.0014413, 0.0018327, -0.00087136, 0.0001735, 7.0225e-06, -5.5e-06),
    5: (-33.0153, 0.00036773, -0.0025261, 0.0044379, -0.0054763, 0.0041383, -0.0017, 0.00036178, -1.7e-05, -3.899e-06),
    6: (40.9491, -0.0054061, 1.0791e-05, -0.0043853, 0.0045765, -0.0022436, 0.00028073, 0.00026447, -0.00011451, 1.389e-05),
    7: (49.9619, -0.0066498, -0.012864, 0.01667, -0.023161, 0.01935, -0.010294, 0.0033324, -0.0005869, 4.1367e-05),
    8: (5.3392, 0.00992, -0.072634, 0.088139, -0.071592, 0.038523, -0.013835, 0.0032196, -0.00044081, 2.693e-05),
    9: (-99.0, 0.006364, -0.077531, 0.072681, -0.041573, 0.014852, -0.0031032, 0.00032067, -5.3277e-06, -1.1397e-06),
    10: (99.0, 0.00056018, -0.037161, 0.027511, -0.012373, 0.003556, -0.00060362, 4.7263e-05, 6.192e-07, -2.43e-07),
    11: (9.2717, -0.0080241, 0.0018631, -0.0017882, 0.00095977, -0.00033261, 6.8906e-05, -8.5253e-06, 5.8882e-07, -1.7216e-08),
    12: (-99.0, -0.04299, 0.015497, -0.0052764, 0.001698, -0.00041931, 6.7893e-05, -6.6024e-06, 3.4808e-07, -7.6372e-09),
    13: (-11.9934, 0.0069174, -0.0081324, 0.0023122, -0.00060108, 0.00011263, -1.4079e-05, 1.1132e-06, -4.9067e-08, 8.9913e-10),
    14: (31.8318, 0.026803, -0.0099623, 0.0015776, -0.00016593, 1.0733e-05, -2.2584e-07, -1.7776e-08, 1.246e-09, -2.2999e-11),
    15: (-2.4902, -0.0090025, 0.00088325, 0.00017604, -3.6327e-05, 2.9675e-06, -1.3589e-07, 3.6591e-09, -5.4279e-11, 3.4247e-13),
    16: (0.0246, -0.024467, 0.0044921, -0.00073142, 8.4201e-05, -6.379e-06, 3.0628e-07, -8.939e-09, 1.4485e-10, -1.0021e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.8179, 0.9235, 1.55),  # 1
    (13.39, 0.2156, None),
    (5.8996, 0.25, 1.68),
    (3.5774, 0.2863, None),
    (11.7999, 0.3816, 1.55),  # 5
    (24.4386, 0.2969, None),
    (-15.6866, 0.6245, 1.57),
    (-11.6571, 0.1013, None),
    (53.9045, 0.3, 1.68),
    (63.9714, 0.6292, None),  # 10
    (-65.9064, 0.3836, 1.57),
    (-140.4483, 0.4526, None),
    (3.7045, 0.695, 1.55),
    (55.2758, 0.9354, None),
    (-3.5785, 0.5153, 1.54),  # 15
    (6.3201, 0.1953, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.6445, None),  # 18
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

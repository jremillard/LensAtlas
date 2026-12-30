"""Miniature camera lens, 10 elements, 5.44 mm, f/1.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, -0.01631, 0.030927, -0.024131, 0.0094162, -0.0019399, 0.00020209, -8.3969e-06),
    2: (0.0, -0.032704, 0.024159, -0.013979, 0.0050118, -0.0010555, 0.00012005, -5.7071e-06),
    3: (0.0, 0.03315, -0.00052322, -0.0062926, 0.0025608, -0.00042343, 2.7599e-05, -2.5914e-07),
    4: (0.0, 0.061968, -0.024229, 0.0096301, -0.0045505, 0.001437, -0.00023778, 1.5789e-05),
    5: (0.0, -0.036767, 0.00044621, 0.0053353, -0.0039643, 0.0014655, -0.00026774, 1.8916e-05),
    6: (0.0, -0.040399, 0.012306, -0.0098646, 0.0054675, -0.0016357, 0.00027948, -2.0749e-05),
    7: (0.0, 0.0046038, -0.0022607, 0.00043657, -0.0015137, 0.00087427, -0.00019063, 1.5562e-05),
    8: (0.0, 0.0022862, 0.0016807, -0.00078777, -0.00065536, 0.000494, -0.00012465, 1.2063e-05),
    9: (0.0, 0.00038249, -0.017235, 0.0060005, -0.0036223, 0.0016356, -0.00033366, 2.6137e-05),
    10: (0.0, 0.0047716, -0.014124, 0.004117, -0.0015664, 0.00056716, -9.5335e-05, 6.1208e-06),
    11: (0.0, -0.035119, -0.004955, 0.011726, -0.0049506, 0.00084044, -4.492e-05, -9.8841e-07),
    12: (0.0, -0.052164, 0.0080237, 0.001391, -0.00079037, 3.0825e-05, 1.9651e-05, -1.8788e-06),
    13: (0.0, -0.010422, 0.0042191, -0.00042614, -2.4872e-05, 9.2485e-06, -7.5409e-07, 2.0633e-08),
    14: (0.0, 0.0018484, 0.003494, -0.001146, 0.00024306, -2.911e-05, 1.7169e-06, -3.8873e-08),
    15: (0.0, 0.015549, -0.0077553, 0.0022376, -0.00038702, 3.7428e-05, -1.8801e-06, 3.8612e-08),
    16: (0.0, -0.017859, -0.0039767, 0.0025915, -0.00049386, 4.6539e-05, -2.2079e-06, 4.2034e-08),
    17: (-1.0, -0.020906, 0.0027404, -0.00026807, 1.9725e-05, -9.6938e-07, 2.767e-08, -3.4361e-10),
    18: (0.0, 0.0093641, -0.0017323, 0.00018724, -1.3262e-05, 5.7288e-07, -1.3287e-08, 1.2592e-10),
    19: (-1.0, -0.0044455, 0.0033062, -0.00046611, 3.247e-05, -1.1485e-06, 1.6793e-08, -2.3244e-11),
    20: (0.0, 0.0094631, -0.0018584, 0.00017151, -9.4268e-06, 3.0183e-07, -5.1357e-09, 3.5776e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.9483, 0.8108, 1.55),  # 1
    (5.2495, 0.0376, None),
    (23.0677, 0.21, 1.66),
    (14.8305, 0.02, None),
    (2.7128, 0.211, 1.67),  # 5
    (2.7029, 0.1787, None),
    (4.6344, 0.298, 1.59),
    (5.8159, 0.651, None),
    (35.3871, 0.21, 1.66),
    (783.8958, 0.1452, None),  # 10
    (163.0492, 0.21, 1.58),
    (8.3225, 0.1776, None),
    (-15.7916, 0.6732, 1.6),
    (-4.2321, 0.02, None),
    (-9.5197, 0.21, 1.6),  # 15
    (221.4168, 0.1351, None),
    (4.0934, 1.0812, 1.64),
    (-16.9626, 1.3952, None),
    (-3.0351, 0.21, 1.63),
    (-29.1744, 0.0216, None),  # 20
    (0.0, 0.21, 1.52),
    (0.0, 0.64, None),  # 22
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

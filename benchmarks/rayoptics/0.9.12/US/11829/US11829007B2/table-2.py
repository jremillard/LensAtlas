"""Miniature camera lens, 9 elements, 5.71 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.29  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.8488, -0.0002138, 0.005395, -0.008577, 0.007189, -0.003548, 0.0008214, -7.622e-05),
    2: (-2.58, -0.02883, -0.009299, -0.0004908, 0.001258, -0.0002761, 0.0006475, -0.0002062),
    3: (-0.05621, -0.04828, -0.01448, 0.002513, 0.000448, 0.001764, -0.0003038, -4.637e-05),
    4: (0.0, 0.004849, -0.009888, 0.001056, 0.003776, -0.00206, 0.0003208, 9.05e-05),
    5: (0.2476, 0.003576, 0.006534, -0.009072, 0.004643, -0.003484, 0.001773, -0.0002892),
    6: (-1.322, -0.0003181, 0.01209, -0.006676, -0.000229, 0.001044, 0.000235, -0.0001507),
    7: (76.46, -0.01884, -0.01588, 0.008629, -0.004285, -0.001373, 0.001461, -0.0003388),
    8: (0.0, -0.0468, -0.01304, 0.0004392, -0.0003036, 0.0008257, -0.0001387, -2.64e-05),
    9: (0.0, -0.06508, 0.002761, 0.0007889, 0.002393, -0.000353, 6.593e-06, -2.662e-05),
    10: (0.0, -0.04497, -0.01173, 0.01799, -0.007803, 0.001955, -0.0002377, 2.543e-05),
    11: (0.0, -0.05751, 0.003376, -0.0004518, 0.00208, -0.0003533, 5.173e-05, -8.939e-06),
    12: (0.0, -0.03709, -0.01242, 0.01867, -0.007876, 0.001813, -0.0002282, 1.7e-05),
    13: (0.0, 0.009466, -0.01708, 0.006102, -0.002137, 0.0004637, -7.742e-05, 3.783e-06),
    14: (0.0, 0.01124, -0.01228, -1.439e-05, 0.001174, -0.000267, 2.074e-05, -5.189e-07),
    15: (0.0, 0.00194, -0.02362, 0.008911, -0.001994, 0.0002841, -2.219e-05, 4.993e-07),
    16: (-1.467, -0.009682, -0.01114, 0.004276, -0.0008287, 9.1e-06, -5.24e-06, 1.112e-07),
    17: (-20.56, -0.05273, -0.003648, 0.003751, -0.0006166, 4.574e-06, -1.623e-06, 2.221e-08),
    18: (-5.694, -0.03539, 0.005957, -0.0006933, 5.34e-06, -2.474e-06, 6.054e-08, -6.019e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.38, 0.577, 1.5443),  # 1
    (2.377, 0.077, None),
    (2.486, 0.596, 1.5443),
    (203.834, 0.03, None),
    (8.309, 0.25, 1.6707),  # 5
    (3.537, 0.407, None),
    (13.17, 0.423, 1.5443),
    (19.186, 0.039, None),
    (21.644, 0.314, 1.5443),
    (-32.795, 0.405, None),  # 10
    (-4.574, 0.251, 1.5443),
    (-4.302, 0.049, None),
    (-20.039, 0.675, 1.5443),
    (-34.006, 0.03, None),
    (5.663, 0.589, 1.6707),  # 15
    (5.909, 0.356, None),
    (3.545, 0.829, 1.5443),
    (2.003, 0.36, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.664, None),  # 20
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

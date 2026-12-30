"""Miniature camera lens, 6 elements, 5.49 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.4202, -0.0071266, 0.0054169, -0.021395, 0.041387, -0.053293, 0.043453, -0.021727, 0.0060444, -0.00072347),
    3: (-27.9565, -0.0057888, 0.018303, -0.060324, 0.12914, -0.16524, 0.12763, -0.058628, 0.014695, -0.0015424),
    4: (0.0, -0.00044676, 0.027343, -0.058195, 0.12085, -0.16391, 0.13575, -0.066425, 0.017614, -0.0019292),
    5: (3.9026, 0.014719, 0.0074621, 0.084759, -0.34818, 0.73571, -0.90367, 0.64831, -0.25177, 0.041051),
    6: (-60.589, -0.08139, 0.14393, -0.58238, 1.4194, -2.2174, 2.1584, -1.266, 0.40741, -0.054816),
    7: (14.6488, -0.10949, 0.0566, 0.066144, -0.3676, 0.62685, -0.60627, 0.34579, -0.10777, 0.014217),
    8: (-98.3271, -0.13199, 0.068469, 0.014348, -0.085944, 0.098705, -0.074308, 0.038118, -0.011241, 0.0013826),
    9: (71.911, -0.10695, 0.04837, -0.021864, 0.020757, -0.023286, 0.015934, -0.005891, 0.0011013, -8.196e-05),
    10: (-87.6913, -0.012933, -0.02611, 0.025522, -0.014709, 0.0054561, -0.0013621, 0.00021903, -1.9861e-05, 7.564e-07),
    11: (-38.73, -0.053344, 0.019523, -0.0065036, 0.0041093, -0.0019656, 0.00052045, -7.5893e-05, 5.7605e-06, -1.78e-07),
    12: (-22.7427, -0.2469, 0.12152, -0.034678, 0.0066223, -0.00086021, 7.4709e-05, -4.1449e-06, 1.3277e-07, -1.8685e-09),
    13: (-9.6019, -0.096744, 0.039917, -0.010463, 0.0018208, -0.00021459, 1.6705e-05, -8.1636e-07, 2.2736e-08, -2.7687e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.717, None),  # 1
    (1.9283, 0.9124, 1.55),
    (9.4154, 0.1542, None),
    (-17.7444, 0.3368, 1.67),
    (14.35, 0.43, None),  # 5
    (-147.215, 0.2933, 1.62),
    (15.833, 0.1542, None),
    (12.2831, 0.32, 1.67),
    (24.1572, 0.6146, None),
    (11.7104, 0.5403, 1.55),  # 10
    (-4.6923, 0.7069, None),
    (14.5783, 0.5, 1.54),
    (1.7358, 0.7042, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.2235, None),  # 15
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

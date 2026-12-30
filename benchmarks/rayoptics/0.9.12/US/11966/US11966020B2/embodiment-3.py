"""Miniature camera lens, 9 elements, 5.289 mm, f/1.58. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.78676, 0.0025161, 0.0031484, -0.0051493, 0.0045073, -0.0024689, 0.00069916, -8.6247e-05, -1.7487e-06, 1.466e-06),
    2: (-21.05, -0.014441, -0.0026449, 0.00023752, 0.0002724, 5.9176e-05, 3.1604e-06, -4.0911e-06, -1.7376e-06, 4.5822e-07),
    3: (-12.495, -0.024092, -0.0042405, 0.00018194, 0.0004938, 0.00017462, -2.6072e-05, -4.4943e-05, -1.2701e-05, 7.6761e-06),
    4: (-4.5232, -0.050219, 0.0035034, 0.0017583, -0.000141, -0.0006062, 0.0001132, -7.9408e-06, 1.904e-05, -2.1715e-06),
    5: (3623.4, -0.034645, 0.023325, -0.0071424, 0.0026315, -0.0022786, 0.00096562, -9.8724e-05, 4.7061e-06, -3.7553e-06),
    6: (9.358, 0.0044889, 0.0092169, -0.0043186, -0.0023977, 0.00077244, 0.0004918, -9.0006e-05, -5.0795e-05, 1.2247e-05),
    7: (10.87, 0.0022338, 0.0024891, -0.027066, 0.030131, -0.020053, 0.0074066, -0.001238, 7.5423e-05, -3.1856e-06),
    8: (78.769, -0.042006, 0.045928, -0.07772, 0.079397, -0.049252, 0.016692, -0.0023814, -6.7529e-05, 4.12e-05),
    9: (-19.414, -0.055559, 0.038803, -0.073704, 0.068668, -0.038371, 0.010754, -0.0011642, 1.4458e-05, -1.1335e-05),
    10: (-8192.2, -0.0060519, -6.3925e-05, -0.00047279, -0.00033337, -0.00014248, -4.2335e-05, -2.4865e-06, 6.3558e-06, 3.0188e-06),
    11: (-43.431, 0.002828, -0.00022902, -0.00030644, 0.00030398, -0.00027994, -0.00015456, 1.4202e-05, 2.923e-05, -4.6152e-06),
    12: (-37262.0, -0.034967, 0.038568, -0.041765, 0.024116, -0.0083412, 0.0015273, -0.00010918, -1.5829e-06, 3.1127e-07),
    13: (-52.415, -0.097965, 0.08547, -0.057797, 0.021827, -0.0047851, 0.00051217, -2.0416e-05, 3.01e-08, 2.9593e-07),
    14: (-14.064, -0.15505, 0.087188, -0.037499, 0.0090608, -0.0010099, 2.9787e-05, 1.7794e-06, -1.2301e-08, -5.1575e-09),
    15: (-7.9727, -0.018608, -0.025515, 0.015544, -0.0053143, 0.00096909, -8.48e-05, 2.8966e-06, -1.9685e-09, -1.6476e-09),
    16: (278130000.0, 0.054308, -0.058564, 0.025524, -0.0066096, 0.00099175, -7.8449e-05, 2.4918e-06, 4.6294e-10, 3.4299e-10),
    17: (1.1345, -0.12893, 0.043144, -0.0068542, 0.00062343, -3.2638e-05, 9.4398e-07, -1.2098e-08, -1.7381e-10, -3.9135e-12),
    18: (-29.554, -0.083135, 0.030384, -0.0067298, 0.00092461, -7.6687e-05, 3.4741e-06, -6.5159e-08, -1.5448e-11, 1.743e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.401, 0.717, 1.5444),  # 1
    (2.53, 0.044, None),
    (2.165, 0.359, 1.5844),
    (4.374, 0.193, None),
    (107.804, 0.291, 1.6501),  # 5
    (8.645, 0.036, None),
    (5.618, 0.655, 1.5444),
    (22.03, 0.197, None),
    (9.614, 0.262, 1.67),
    (74.433, 0.124, None),  # 10
    (-9.565, 0.42, 1.661),
    (-65.345, 0.267, None),
    (9.313, 0.326, 1.67),
    (3.776, 0.14, None),
    (2.661, 0.543, 1.6359),  # 15
    (-44676.3, 0.785, None),
    (-5.933, 0.33, 1.661),
    (3.757, 0.264, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.343, None),  # 20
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
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
print(json.dumps(out))

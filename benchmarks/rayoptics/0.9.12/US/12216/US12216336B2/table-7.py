"""Wide-angle lens, 9 elements, 3.28 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 0.033855, -0.0086169, 0.0022166, -0.00039419, 4.5378e-05, -2.9368e-06, 7.9767e-08),
    2: (0.0, 0.0079236, -0.0038399, 0.0014125, -0.00036707, 5.175e-05, -3.6503e-06, 1.0222e-07),
    3: (0.0, -0.048989, 0.0068642, 0.0051372, -0.0027899, -0.00095362, 0.0005997, -7.761e-05),
    4: (0.0, 0.0033997, 0.059151, -0.10149, 0.21115, -0.21462, 0.11496, -0.02404),
    5: (0.0, 0.0077872, 0.018042, -0.035334, 0.060163, -0.059498, 0.032494, -0.0083307),
    6: (0.0, 0.0067095, -0.012705, 0.053235, -0.095577, 0.095047, -0.046826, 0.0085107),
    8: (0.0, -0.00233, -0.0037777, -0.0039807, 0.0076874, -0.0086948, 0.0046405, -0.00087891),
    9: (0.0, -0.052989, -0.012009, 0.019832, -0.023608, 0.015775, -0.0059318, 0.00097249),
    10: (0.0, -0.045491, -0.036036, 0.024486, -0.0078264, 0.00066443, 0.00055436, -0.00013088),
    11: (0.0, -0.042396, -0.019931, 0.019393, -0.0071023, 0.0012137, -1.3254e-05, -1.4671e-05),
    12: (0.0, -0.084038, 0.051293, -0.018904, 0.0041481, -0.00048862, 2.0221e-05, 5.7609e-07),
    13: (0.0, -0.16333, 0.063046, -0.012576, -0.00053956, 0.00094263, -0.00019161, 1.2784e-05),
    14: (-1.2984, -0.070476, 0.0047961, 0.0031022, -0.0014068, 0.00026351, -2.3171e-05, 7.8044e-07),
    15: (0.0, 0.032998, -0.028812, 0.0097145, -0.0012196, -2.7575e-05, 1.8299e-05, -1.0903e-06),
    16: (-0.7992, -0.13582, 0.0055386, 0.0090266, -0.0028597, 0.00040845, -3.0138e-05, 9.4007e-07),
    17: (-1.0242, -0.16367, 0.046806, -0.00764, 0.00072755, -3.868e-05, 9.8726e-07, -7.0527e-09),
    18: (-0.9645, -0.05289, 0.029063, -0.0062341, 0.00069085, -4.0603e-05, 1.1576e-06, -1.1524e-08),
    19: (0.0, -0.032099, 0.0075492, -0.0010722, 8.9866e-05, -4.5009e-06, 1.2598e-07, -1.5279e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-4993.3651, 0.7009, 1.57),  # 1
    (4.8457, 0.3391, None),
    (1.9896, 0.2897, 1.67),
    (1.8192, 0.6976, None),
    (8.3117, 0.3344, 1.54),  # 5
    (-116.8107, 0.0587, None),
    (0.0, 0.2121, None),
    (17.1185, 0.7458, 1.54),
    (-3.679, 0.4046, None),
    (9.3321, 0.3081, 1.67),  # 10
    (6.179, 0.1205, None),
    (5.4095, 0.5711, 1.54),
    (3.7966, 0.2248, None),
    (2.3118, 0.956, 1.54),
    (-4.4177, 0.4716, None),  # 15
    (2.7806, 0.25, 1.67),
    (2.4604, 0.4289, None),
    (-3.5935, 0.25, 1.67),
    (6.5203, 0.1862, None),
    (0.0, 0.21, 1.52),  # 20
    (0.0, 0.54, None),  # 21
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

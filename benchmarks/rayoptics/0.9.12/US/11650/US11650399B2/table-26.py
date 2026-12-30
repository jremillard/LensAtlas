"""Miniature camera lens, 7 elements, 3.89 mm, f/1.57. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.1442, 0.001384, 0.011655, -0.02636, 0.043515, -0.03805, 0.018005, -0.00365, 0.0, 0.0),
    3: (99.0, -0.05026, 0.21747, -0.40475, 0.4706, -0.33896, 0.13681, -0.02354, 0.0, 0.0),
    4: (5.9161, -0.17586, 0.41278, -0.70349, 0.83569, -0.63817, 0.28422, -0.05544, 0.0, 0.0),
    5: (1.1557, -0.1465, 0.2183, -0.18432, -0.09788, 0.50701, -0.52052, 0.20102, 0.0, 0.0),
    6: (-16.8624, -0.078374, 0.015079, -0.04926, -0.30355, 1.6618, -3.6514, 4.2834, -2.6069, 0.65226),
    7: (-69.8681, -0.086009, -0.15797, 0.60777, -2.1024, 4.6414, -6.4016, 5.4247, -2.5835, 0.52674),
    8: (22.5229, -0.089624, -0.078173, 0.084972, -0.37329, 1.1557, -2.0533, 2.2222, -1.3383, 0.33976),
    9: (30.3891, -0.034364, -0.069564, 0.11048, -0.25724, 0.41301, -0.39664, 0.22911, -0.07504, 0.010893),
    10: (-43.4151, 0.026075, -0.053063, 0.022603, -0.01113, -0.01813, 0.032003, -0.01839, 0.004535, -0.0004),
    11: (-1.0145, 0.051063, -0.026325, -0.01347, 0.057869, -0.08158, 0.058737, -0.02244, 0.004358, -0.00034),
    12: (-11.4542, -0.04409, -0.044537, 0.049937, -0.04636, 0.026107, -0.00845, 0.001595, -0.00016, 7.05e-06),
    13: (-7.4272, -0.068473, 0.011526, -0.00798, 0.002692, 0.000132, -0.00024, 4.89e-05, -3.6e-06, 6.17e-08),
    14: (-3.2277, -0.063481, 0.030023, 0.004717, -0.0063, 0.001982, -0.00032, 2.86e-05, -1.3e-06, 1.75e-08),
    15: (-35.5615, -0.064758, 0.035992, -0.01533, 0.0055, -0.00149, 0.000269, -3e-05, 1.87e-06, -5e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.5537, None),  # 1
    (1.732, 0.68, 1.55),
    (28.2159, 0.0599, None),
    (4.9915, 0.2008, 1.65),
    (2.2365, 0.3532, None),  # 5
    (17.1106, 0.3527, 1.55),
    (-12.6381, 0.1869, None),
    (-5.4989, 0.4471, 1.65),
    (-8.3859, 0.3426, None),
    (-5.0794, 0.6233, 1.55),  # 10
    (-1.5169, 0.025, None),
    (2.3072, 0.3074, 1.65),
    (1.9058, 0.5854, None),
    (-2.4187, 0.28, 1.55),
    (5.241, 0.1014, None),  # 15
    (0.0, 0.11, 1.52),
    (0.0, 0.4042, None),  # 17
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

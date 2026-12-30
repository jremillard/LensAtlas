"""Miniature camera lens, 7 elements, 4.08 mm, f/1.57. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.1609, -0.01166, 0.004829, -0.05581, 0.1087, -0.12983, 0.096836, -0.04267, 0.010236, -0.00107),
    3: (0.8311, 0.054105, -0.23974, 0.21479, 0.07911, -0.3313, 0.33256, -0.17089, 0.044878, -0.00497),
    4: (0.1383, 0.081733, -0.18717, -0.00695, 0.70934, -1.4721, 1.6574, -1.1225, 0.42862, -0.07146),
    5: (54.3589, -0.00479, -0.06229, 0.06611, 0.12473, -0.3961, 0.42268, -0.17857, -8.6e-05, 0.012797),
    6: (-5.2185, -0.06003, -0.04485, 0.32852, -0.78923, 1.467, -1.9346, 1.6292, -0.77259, 0.15419),
    7: (-0.2444, -0.07216, 0.11156, -0.33247, 1.1102, -2.1665, 2.53, -1.7058, 0.60295, -0.08338),
    8: (99.0, -0.00603, -0.21552, 0.97194, -2.9793, 5.6908, -6.8679, 5.1111, -2.1406, 0.38858),
    9: (99.0, -0.15592, 0.23442, -0.62732, 1.4739, -2.6149, 2.87, -1.7963, 0.58211, -0.0738),
    10: (-62.2636, -0.23649, 0.18222, -0.19078, 0.4956, -1.1744, 1.3696, -0.78249, 0.19943, -0.01513),
    11: (59.7388, -0.17564, 0.10255, -0.24389, 0.67647, -1.0666, 0.94467, -0.47449, 0.12684, -0.01404),
    12: (-99.0, -0.04023, -0.01251, -0.12356, 0.25801, -0.23757, 0.11719, -0.03124, 0.004167, -0.00021),
    13: (-8.7322, -0.09804, 0.1064, -0.16217, 0.15839, -0.08412, 0.025972, -0.00474, 0.000479, -2.1e-05),
    14: (-1.1667, -0.12794, 0.006405, 0.036111, -0.01471, 0.001984, 0.000101, -6.1e-05, 6.8e-06, -2.6e-07),
    15: (-9.4139, -0.14207, 0.10127, -0.05794, 0.023955, -0.00699, 0.001385, -0.00018, 1.31e-05, -4.2e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.4082, None),  # 1
    (1.9468, 0.4335, 1.55),
    (3.0008, 0.03, None),
    (2.5584, 0.6119, 1.55),
    (18.3072, 0.0037, None),  # 5
    (3.2185, 0.22, 1.67),
    (2.0045, 0.3247, None),
    (86.5686, 0.4172, 1.55),
    (300.0, 0.088, None),
    (11.2649, 0.3196, 1.67),  # 10
    (11.7359, 0.2909, None),
    (-71.1246, 0.616, 1.55),
    (-1.3452, 0.2735, None),
    (-4.1508, 0.3, 1.54),
    (1.4405, 0.2865, None),  # 15
    (0.0, 0.3, 1.52),
    (0.0, 0.4735, None),  # 17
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

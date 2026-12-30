"""Miniature camera lens, 8 elements, f/1.596. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.0633, 0.0433, -0.1029, 0.2763, -0.4432, 0.4446, -0.28, 0.1065, -0.0224, 0.002),
    2: (5.7198, -0.0446, 0.0892, -0.2735, 0.5366, -0.6849, 0.5629, -0.2886, 0.084, -0.0106),
    3: (-4.7433, -0.0954, 0.3142, -1.2053, 3.1368, -5.0428, 5.0474, -3.0623, 1.0313, -0.1479),
    4: (-6.8939, -0.0489, 0.0707, 0.042, -0.6661, 2.0606, -3.2101, 2.7869, -1.2842, 0.2464),
    5: (-9.545, -0.084, 0.4445, -2.3444, 6.5487, -11.2592, 12.027, -7.761, 2.7681, -0.4176),
    6: (-8.1202, -0.0609, -0.0304, 0.1542, -0.5663, 0.9636, -0.9982, 0.6448, -0.232, 0.0344),
    7: (8.393, -0.282, 0.6104, -2.0586, 4.442, -6.1262, 5.3184, -2.7949, 0.8116, -0.1003),
    8: (-16.9723, -0.208, 0.3147, -0.8767, 1.6222, -1.9279, 1.4724, -0.6933, 0.1816, -0.02),
    9: (-27.606, -0.0707, 0.2362, -0.5507, 0.6652, -0.4825, 0.2246, -0.0676, 0.012, -0.001),
    10: (-1.2807, 0.1478, -0.2466, 0.2136, -0.1292, 0.0622, -0.0209, 0.0042, -0.0005, 0.0),
    11: (-3.6588, 0.1163, -0.2758, 0.2744, -0.1767, 0.0706, -0.0171, 0.0024, -0.0002, 0.0),
    12: (1.5936, -0.0208, 0.0436, -0.0355, 0.0134, -0.0028, 0.0003, 0.0, 0.0, 0.0),
    13: (-4.2761, 0.0942, -0.1361, 0.0794, -0.0254, 0.0049, -0.0006, 0.0, 0.0, 0.0),
    14: (-43.4471, 0.2139, -0.3417, 0.2495, -0.1017, 0.0248, -0.0037, 0.0003, 0.0, 0.0),
    15: (-99.0, -0.1257, -0.0364, 0.1176, -0.0688, 0.02, -0.0033, 0.0003, 0.0, 0.0),
    16: (-1.3165, -0.2595, 0.1617, -0.0644, 0.0168, -0.0029, 0.0003, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.871, 0.778, 1.546),  # 1
    (9.08, 0.142, None),
    (14.426, 0.23, 1.677),
    (4.308, 0.246, None),
    (5.887, 0.396, 1.546),  # 5
    (11.468, 0.197, None),
    (7.406, 0.256, 1.677),
    (6.67, 0.318, None),
    (-6.091, 0.567, 1.546),
    (-1.673, 0.025, None),  # 10
    (-29.144, 0.3, 1.546),
    (-8.272, 0.025, None),
    (-7.714, 0.35, 1.546),
    (-7.228, 0.264, None),
    (-6.33, 0.3, 1.546),  # 15
    (1.858, 0.153, None),
    (0.0, 0.21, 1.518),
    (0.0, 0.64, None),  # 18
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
out["bf"] = focus(lens)
out["f"] = focal_length(lens)
print(json.dumps(out))

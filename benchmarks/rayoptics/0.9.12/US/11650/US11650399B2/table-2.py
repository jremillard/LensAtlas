"""Miniature camera lens, 7 elements, 3.83 mm, f/1.73. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.2132, 0.000141, 0.052819, -0.17533, 0.3704, -0.42946, 0.26449, -0.06685, 0.0, 0.0),
    2: (-99.0, -0.06059, 0.04783, 0.29203, -1.004, 1.4358, -1.0015, 0.27617, 0.0, 0.0),
    3: (6.2382, -0.13547, 0.088934, 0.25071, -0.928, 1.3686, -0.97908, 0.27914, 0.0, 0.0),
    4: (6.7561, -0.07088, 0.043933, 0.010105, -0.02809, 0.041582, -0.02503, 0.010331, 0.0, 0.0),
    5: (79.4281, -0.08604, -0.10005, 0.61823, -2.7804, 7.4881, -12.599, 12.942, -7.4542, 1.8344),
    6: (99.0, -0.14186, 0.099935, -0.55614, 1.4347, -2.7105, 3.485, -2.756, 1.179, -0.20332),
    7: (38.1189, -0.18288, 0.14129, -0.55846, 1.4081, -2.7618, 3.8196, -3.2524, 1.5251, -0.30051),
    8: (-37.0595, -0.15391, 0.18459, -0.36159, 0.44382, -0.34557, 0.19837, -0.08573, 0.024322, -0.00317),
    9: (98.5699, -0.05636, 0.16625, -0.30213, 0.30522, -0.18379, 0.068808, -0.01594, 0.002125, -0.00013),
    10: (-2.1655, 0.068635, -0.13568, 0.21013, -0.20667, 0.12934, -0.05026, 0.01177, -0.00153, 8.49e-05),
    11: (-99.0, 0.073545, -0.16039, 0.1503, -0.10809, 0.053637, -0.01751, 0.003544, -0.00039, 1.81e-05),
    12: (-44.8287, 0.063654, -0.1124, 0.078434, -0.03735, 0.012276, -0.00269, 0.000372, -2.9e-05, 1.04e-06),
    13: (24.2724, -0.18916, 0.087448, -0.02081, 0.005113, -0.00167, 0.000411, -5.9e-05, 4.42e-06, -1.4e-07),
    14: (-6.4549, -0.13549, 0.08059, -0.03497, 0.011049, -0.00245, 0.000364, -3.4e-05, 1.83e-06, -4.3e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.7138, 0.5957, 1.55),  # 1
    (8.7975, 0.025, None),
    (7.005, 0.21, 1.65),
    (4.9072, 0.4683, None),
    (-11.0, 0.2803, 1.55),  # 5
    (-30.0, 0.1295, None),
    (-9.7013, 0.4367, 1.65),
    (14.1579, 0.1155, None),
    (17.8944, 0.8093, 1.55),
    (-1.5857, 0.0746, None),  # 10
    (66.0461, 0.4872, 1.65),
    (30.1054, 0.4263, None),
    (-21.4143, 0.28, 1.55),
    (1.567, 0.2279, None),
    (0.0, 0.11, 1.52),  # 15
    (0.0, 0.4042, None),  # 16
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

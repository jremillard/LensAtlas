"""Miniature camera lens, 8 elements, 7.391 mm, f/2.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.37  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.16045, -0.0021551, 0.0097914, -0.015901, 0.016915, -0.012157, 0.0061191, -0.0022369, 0.00055176, -7.0845e-05),
    2: (80.0, -0.024361, 0.061594, -0.032403, -0.054752, 0.11029, -0.086126, 0.035046, -0.0073966, 0.00064341),
    3: (-80.0, 0.010646, -0.098997, 0.3496, -0.64235, 0.68806, -0.4461, 0.17243, -0.036544, 0.003269),
    4: (-80.0, 0.0020237, -0.04398, 0.22545, -0.53402, 0.70791, -0.55544, 0.25551, -0.063552, 0.0065936),
    5: (-18.561, -0.12817, 0.37727, -0.79578, 1.2213, -1.2486, 0.84856, -0.3757, 0.098764, -0.011642),
    6: (-0.06033, -0.13103, 0.40246, -1.1178, 2.3931, -3.3852, 3.1574, -1.8629, 0.62804, -0.091585),
    7: (-15.676, 0.0009769, -0.012311, 0.13108, -0.5635, 1.2813, -1.6615, 1.2373, -0.49172, 0.078962),
    8: (13.011, -0.0074032, 0.050999, -0.20628, 0.48058, -0.68101, 0.57389, -0.2716, 0.058286, -0.0027708),
    9: (-44.929, -0.29233, 0.11713, -0.10544, 0.51472, -1.368, 2.0167, -1.6698, 0.72921, -0.13259),
    10: (-23.745, -0.11391, -0.13798, 0.40816, -0.49768, 0.37607, -0.15658, 0.028529, -0.00043975, -0.00031),
    11: (-14.97, -0.056525, 0.03785, -0.14601, 0.18822, -0.12992, 0.053902, -0.01321, 0.0017507, -9.6659e-05),
    12: (-20.771, -0.11596, 0.15304, -0.22363, 0.17469, -0.074636, 0.017069, -0.0016629, -2.6294e-05, 1.1443e-05),
    13: (-12.308, -0.11012, 0.13619, -0.15736, 0.1061, -0.041851, 0.010226, -0.0015288, 0.00012662, -4.3765e-06),
    14: (-2.6049, -0.04007, -0.012536, 0.036159, -0.032446, 0.01484, -0.0037999, 0.00054899, -4.116e-05, 1.2349e-06),
    15: (-0.079133, 0.00039797, -0.0042718, 0.0068845, -0.0058745, 0.002825, -0.00076352, 0.00010693, -5.4563e-06, -9.7053e-08),
    16: (0.29452, 0.00056254, -0.0055069, 0.0090327, -0.007539, 0.0035822, -0.0010089, 0.00016591, -1.46e-05, 5.3064e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.946, 1.046, 1.5444),  # 1
    (450.485, 0.024, None),
    (35.671, 0.28, 1.6153),
    (-63.424, 0.024, None),
    (5.344, 0.23, 1.67),  # 5
    (2.238, 0.619, None),
    (-10.796, 0.352, 1.5444),
    (-8.605, 0.84, None),
    (6.439, 0.282, 1.5444),
    (2.38, 0.856, None),  # 10
    (-6.161, 0.547, 1.67),
    (-3.715, 0.05, None),
    (-4.15, 0.45, 1.5444),
    (-8.259, 0.148, None),
    (-4.344, 0.474, 1.67),  # 15
    (-4.36, 0.1, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.29, None),  # 18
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

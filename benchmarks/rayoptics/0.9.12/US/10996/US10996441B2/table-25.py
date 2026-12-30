"""Miniature camera lens, 7 elements, 4.48 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-2.0623, 0.0169, -0.0105, 0.0113, -0.0291, 0.0432, -0.0446, 0.0292, -0.0101, 0.00137),
    2: (-9.9918, 0.0305, -0.146, 0.226, -0.371, 0.536, -0.504, 0.289, -0.0921, 0.0125),
    3: (-8.0058, 0.0638, -0.143, 0.197, -0.334, 0.503, -0.441, 0.215, -0.0547, 0.00559),
    4: (-28.7993, -0.0607, -0.0447, 0.281, -0.747, 1.31, -1.49, 1.02, -0.377, 0.0577),
    5: (0.0, -0.0801, -0.0084, 0.394, -1.12, 1.89, -2.07, 1.41, -0.521, 0.0791),
    6: (-1.7282, -0.0215, 0.0076, 0.182, -0.515, 0.73, -0.579, 0.217, 0.00847, -0.0234),
    7: (0.0, -0.0653, 0.0321, -0.363, 1.2, -2.44, 3.14, -2.48, 1.12, -0.22),
    8: (1.7381, -0.0422, -0.015, 0.0161, -0.254, 0.591, -0.689, 0.46, -0.161, 0.0225),
    9: (0.0, -0.0579, 0.152, -0.305, 0.394, -0.413, 0.279, -0.0988, 0.0143, -0.000182),
    10: (-47.148, -0.132, 0.13, -0.144, 0.177, -0.199, 0.14, -0.0555, 0.0113, -0.00094),
    11: (-3.2312, -0.00814, -0.125, 0.168, -0.165, 0.112, -0.0505, 0.0143, -0.00224, 0.000146),
    12: (0.0, 0.115, -0.136, 0.084, -0.0416, 0.016, -0.00433, 0.00076, -7.55e-05, 3.19e-06),
    13: (-3.0656, -0.385, 0.306, -0.182, 0.0772, -0.0218, 0.00398, -0.00045, 2.86e-05, -7.86e-07),
    14: (-4.2473, -0.193, 0.137, -0.0724, 0.0265, -0.00653, 0.00106, -0.000109, 6.36e-06, -1.62e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8899, 0.4361, 1.54),  # 1
    (2.1931, 0.1112, None),
    (2.0132, 0.5022, 1.55),
    (13.5924, 0.03, None),
    (9.5576, 0.21, 1.67),  # 5
    (3.6641, 0.45, None),
    (0.0, 0.3718, 1.55),
    (-16.336, 0.2804, None),
    (-6.9583, 0.2937, 1.67),
    (-21.9216, 0.2217, None),  # 10
    (3.2377, 0.6296, 1.55),
    (-562.949, 0.3009, None),
    (1.7587, 0.3294, 1.54),
    (0.9739, 0.8273, None),
    (0.0, 0.2495, 1.52),  # 15
    (0.0, 0.106, None),  # 16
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

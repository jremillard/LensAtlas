"""Miniature camera lens, 7 elements, 6.16 mm, f/1.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.0067, -0.0018426, -0.0037398, 0.0077284, -0.011593, 0.010242, -0.0056101, 0.0018333, -0.00032905, 2.4234e-05),
    3: (-4.9012, -0.022675, 0.040823, -0.028643, 0.0075233, 0.0067177, -0.0082625, 0.003946, -0.0009304, 8.9145e-05),
    4: (-99.0, -0.032909, 0.023761, 0.0048273, -0.042969, 0.065402, -0.050834, 0.022052, -0.0050927, 0.00048945),
    5: (0.4289, -0.15837, 0.21438, -0.52221, 0.80163, -0.69459, 0.34597, -0.094257, 0.011531, -0.00024164),
    6: (0.0596, -0.19522, 0.27022, -0.61983, 0.95523, -0.82685, 0.3818, -0.073562, -0.0039925, 0.0025312),
    7: (-1.1538, -0.026399, 0.11721, -0.33394, 1.0303, -1.9668, 2.4315, -1.9047, 0.85629, -0.16627),
    8: (-13.6631, -0.026949, 0.036528, 0.22641, -0.68072, 1.2611, -1.4516, 0.99105, -0.36402, 0.05582),
    9: (-4.5624, -0.059357, 0.065312, 0.093549, -0.36098, 0.7897, -1.0812, 0.90468, -0.43218, 0.093044),
    10: (99.0, -0.09822, -0.22407, 1.2623, -4.4618, 9.7171, -13.277, 11.056, -5.1397, 1.0207),
    11: (44.6561, -0.089941, -0.050241, 0.28271, -0.86358, 1.5563, -1.7225, 1.148, -0.42525, 0.067507),
    12: (-51.497, -0.17441, 0.14886, -0.42279, 0.6525, -0.66124, 0.4352, -0.17255, 0.037086, -0.0033094),
    13: (-86.4871, -0.094953, -0.024744, -0.037765, 0.093595, -0.10104, 0.066373, -0.024621, 0.0046925, -0.00035834),
    14: (2.3477, -0.34411, 0.49537, -0.53947, 0.42605, -0.22522, 0.076859, -0.016185, 0.0019103, -9.6685e-05),
    15: (1.1701, -0.34829, 0.4154, -0.39614, 0.27737, -0.1323, 0.041086, -0.0079327, 0.00086457, -4.0556e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.8967, None),  # 1
    (1.8697, 1.2642, 1.55),
    (-11.3098, 0.0323, None),
    (134.8342, 0.24, 1.67),
    (3.2085, 0.03, None),  # 5
    (2.5, 0.24, 1.65),
    (2.3, 0.4208, None),
    (8.9201, 0.24, 1.55),
    (4.51, 0.4337, None),
    (489.1238, 0.3767, 1.67),  # 10
    (-10.1881, 0.7097, None),
    (4.5229, 0.24, 1.55),
    (3.7189, 0.5382, None),
    (-4.2172, 0.3843, 1.54),
    (62.4423, 0.392, None),  # 15
    (0.0, 0.11, 1.52),
    (0.0, 0.2981, None),  # 17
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

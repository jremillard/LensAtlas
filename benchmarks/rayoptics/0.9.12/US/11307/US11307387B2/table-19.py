"""Miniature camera lens, 7 elements, 4.25 mm, f/1.48. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.7592, 0.031166, -0.011016, 0.023367, -0.037078, 0.03104, -0.015055, 0.0036836, -0.00033793, 0.0),
    2: (-24.4763, 0.041577, 0.014613, -0.086373, 0.064292, -0.026048, 0.010308, -0.0035955, 0.00056944, 0.0),
    3: (-5.904, -0.074484, 0.15505, -0.25889, 0.24075, -0.14337, 0.060226, -0.016047, 0.0019228, 0.0),
    4: (-3.8386, -0.083345, 0.18187, -0.31147, 0.36322, -0.27422, 0.13001, -0.032635, 0.0028225, 0.0),
    5: (0.4231, -0.058667, 0.044037, -0.047229, -0.0082598, 0.084418, -0.10321, 0.058285, -0.012833, 0.0),
    6: (5.0, -0.015378, -0.0012549, -0.047296, 0.11429, -0.16797, 0.13703, -0.055629, 0.0085678, 0.0),
    7: (-99.0, -0.1082, 0.17397, -0.76084, 1.965, -3.3197, 3.5925, -2.3668, 0.86885, -0.13763),
    8: (5.0, -0.13591, 0.19794, -0.47343, 0.65705, -0.57919, 0.32354, -0.088911, 0.0024451, 0.0024465),
    9: (-99.0, -0.10841, 0.17582, -0.17576, 0.0055332, 0.071279, -0.048519, 0.033287, -0.018658, 0.0039353),
    10: (-86.2296, -0.16401, 0.2309, -0.22353, 0.19451, -0.23728, 0.21545, -0.10682, 0.026432, -0.0025799),
    11: (-70.1298, 0.13647, -0.45756, 0.58251, -0.48917, 0.252, -0.077672, 0.013833, -0.0012687, 4.2235e-05),
    12: (-8.9672, 0.10692, -0.28683, 0.2892, -0.19005, 0.082304, -0.023056, 0.0040263, -0.00040028, 1.7393e-05),
    13: (-65.1972, -0.22245, 0.088663, -0.014964, 0.0009602, -1.1445e-07, 6.9475e-06, -1.6014e-06, 6.2441e-08, 1.2428e-09),
    14: (-9.7969, -0.13337, 0.068143, -0.030203, 0.01043, -0.0024716, 0.00036953, -3.2587e-05, 1.5234e-06, -2.8592e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.9327, 0.6598, 1.55),  # 1
    (4.2266, 0.0604, None),
    (2.7451, 0.25, 1.67),
    (1.7132, 0.1564, None),
    (2.1845, 0.5972, 1.55),  # 5
    (18.9173, 0.4525, None),
    (-92.1335, 0.3111, 1.67),
    (282.3978, 0.2438, None),
    (-19.5222, 0.3022, 1.67),
    (-4.0014, 0.1612, None),  # 10
    (-14.2454, 0.3501, 1.67),
    (14.0214, 0.2007, None),
    (3.2985, 0.4512, 1.54),
    (1.4393, 0.2239, None),
    (0.0, 0.11, 1.52),  # 15
    (0.0, 0.55, None),  # 16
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

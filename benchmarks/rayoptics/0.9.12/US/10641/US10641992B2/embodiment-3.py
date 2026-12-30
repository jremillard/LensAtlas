"""Miniature camera lens, 7 elements, 4.127 mm, f/1.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.1352, 0.0066629, 0.01024, -0.0088587, 0.0065064, 0.0013599, -0.0029721, 0.0011331),
    2: (-109.3465, -0.052109, 0.064177, -0.017333, -0.012661, 0.0049717, 0.0053529, -0.002619),
    3: (-21.0451, -0.024504, 0.017305, 0.011638, -0.018184, -0.0023408, 0.011207, -0.0041533),
    4: (-5.5892, 0.0043058, 0.0098935, 0.0035585, -0.004706, -0.00020252, -0.00032642, 0.0012809),
    5: (191.7988, -0.013563, -0.035673, -0.017799, 0.0084489, -0.0048501, -0.020059, 0.0087674),
    6: (6.1472, -0.020026, -0.039274, 0.0091745, -0.00017091, -0.0025232, -0.00075052, 0.0010188),
    7: (-94.6719, -0.10754, -0.01216, 0.00059558, 0.0058307, 0.0035639, 0.00047626, -0.0013687),
    8: (-76.2879, -0.086122, -0.0074437, 0.0042503, 0.0024281, 0.00039622, -1.1123e-05, -0.00016282),
    9: (-0.7512, -0.034191, -0.013873, 0.00038188, 0.0060018, 0.0010441, -0.00059055, -5.9804e-05),
    10: (-2.7384, -0.073104, 0.010505, -0.00077694, 0.00030408, 0.00041507, 0.00010385, -5.5575e-05),
    11: (5.6803, -0.051381, 0.0057503, 0.00030957, -0.00099864, 0.00015439, 1.198e-05, -2.0074e-06),
    12: (-24.9369, -0.01474, -0.0018937, 0.00011146, 2.5246e-05, 3.2615e-06, 9.172e-08, -7.2614e-08),
    13: (276.6256, -0.027952, 0.0039878, 3.4004e-05, -1.9336e-05, -4.1638e-07, 7.7305e-08, 2.6794e-10),
    14: (-8.1582, -0.031606, 0.0055259, -0.00061933, 2.3962e-05, 5.447e-07, 1.4106e-08, -3.5253e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.025, 0.548, 1.5441),  # 1
    (5.002, 0.069, None),
    (2.846, 0.376, 1.9611),
    (2.343, 0.413, None),
    (-17.047, 0.476, 1.5352),  # 5
    (-3.495, 0.076, None),
    (14.41, 0.204, 1.8202),
    (8.995, 0.373, None),
    (-2.656, 0.841, 1.5352),
    (-1.108, 0.031, None),  # 10
    (8.227, 0.398, 1.5855),
    (3.235, 0.458, None),
    (-52.21, 0.328, 1.5352),
    (1.899, 0.5, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.262, None),  # 16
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

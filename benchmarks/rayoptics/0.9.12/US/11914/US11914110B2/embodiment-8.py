"""Miniature camera lens, 6 elements, 5.54 mm, f/1.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0173, 0.00047743, 0.0023864, -0.0034031, 0.0033098, -0.0019609, 0.0006968, -0.00016323, 2.6585e-05, -3.3161e-06),
    3: (-68.6098, -0.019753, 0.021802, -0.017495, 0.014738, -0.012321, 0.0074936, -0.0028634, 0.00060723, -5.4691e-05),
    4: (-17.7939, -0.053755, 0.050974, -0.021512, 0.0080293, -0.0078392, 0.0080507, -0.0043557, 0.0011797, -0.00012701),
    5: (-1.1315, -0.035519, 0.047268, -0.037671, 0.060648, -0.083671, 0.073585, -0.037685, 0.010355, -0.0011526),
    6: (63.7804, -0.025235, 0.0040995, -0.0011843, -0.011831, 0.021359, -0.018391, 0.0088409, -0.0022723, 0.00024695),
    7: (-3.7058, -0.087117, 0.061185, -0.083678, 0.090415, -0.073315, 0.042295, -0.016419, 0.0037947, -0.00039101),
    8: (-99.0, -0.103, 0.067252, -0.11947, 0.17267, -0.17206, 0.11155, -0.045002, 0.010195, -0.00098828),
    9: (-23.9932, -0.05995, 0.028359, -0.037625, 0.039499, -0.02662, 0.01126, -0.0029207, 0.00042484, -2.6291e-05),
    10: (99.0, -0.021949, 0.0019926, -0.0056128, 0.0046594, -0.0025959, 0.00098518, -0.00023712, 3.1322e-05, -1.6839e-06),
    11: (-5.7429, -0.016699, -0.000553, 0.0011342, -0.0010255, 0.00046622, -9.8038e-05, 1.0423e-05, -5.4592e-07, 1.1071e-08),
    12: (-3.068, -0.041572, 0.01236, -0.0044245, 0.0014142, -0.00026222, 2.8151e-05, -1.7626e-06, 6.0225e-08, -8.726e-10),
    13: (-17.102, -0.026863, 0.008235, -0.0021921, 0.00043476, -6.2544e-05, 6.1421e-06, -3.8615e-07, 1.3888e-08, -2.1506e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.7302, None),  # 1
    (2.1938, 0.9465, 1.55),
    (10.9421, 0.1298, None),
    (6.9387, 0.2347, 1.67),
    (3.8753, 0.5428, None),  # 5
    (65.3715, 0.5696, 1.54),
    (25.6516, 0.1272, None),
    (14.8986, 0.505, 1.67),
    (32.4416, 0.5896, None),
    (65.3106, 1.0309, 1.55),  # 10
    (-2.1766, 0.5573, None),
    (-2.9898, 0.282, 1.54),
    (2.8601, 0.2383, None),
    (0.0, 0.4707, 1.52),
    (0.0, 0.4755, None),  # 15
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
print(json.dumps(out))

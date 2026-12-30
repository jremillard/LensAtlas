"""Miniature camera lens, 6 elements, 6.08 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.4738, -0.0020049, -0.045466, 0.14501, -0.28788, 0.35407, -0.27422, 0.13061, -0.035107, 0.0040922),
    3: (99.0, -0.0086527, 0.022551, -0.041579, 0.032176, 0.0024373, -0.022906, 0.017233, -0.0058825, 0.0008572),
    4: (-18.8044, -0.063325, 0.056282, -0.051178, -0.12182, 0.38401, -0.44585, 0.26071, -0.074402, 0.0079397),
    5: (-3.9965, -0.04335, 0.20901, -0.42662, 0.42005, -0.24039, 0.29307, -0.47503, 0.34847, -0.089362),
    6: (-2.2809, -0.025167, 0.079916, -0.11341, 0.12669, -0.3397, 0.80193, -0.9654, 0.5555, -0.12255),
    7: (-49.0265, 0.0016399, -0.037416, 0.0042558, 0.036265, -0.034151, -0.0019277, 0.016909, -0.0081753, 0.00098372),
    8: (5.7932, 0.10884, 0.13668, -1.8279, 1.541, 5.7797, -16.444, 18.149, -9.5501, 1.979),
    9: (-23.6824, 0.18172, 1.837, -10.026, 22.065, -27.758, 21.365, -9.9306, 2.5595, -0.28114),
    10: (15.1616, 0.4245, -0.53109, -0.10037, -0.10282, 2.0025, -3.3954, 2.5486, -0.93274, 0.13607),
    11: (-99.0, -0.31098, 0.25522, -0.18107, 0.0067452, 0.25792, -0.37437, 0.24315, -0.076603, 0.0095144),
    12: (-1.4322, -0.077703, -0.69067, 2.3644, -3.3411, 2.6627, -1.2857, 0.37468, -0.060901, 0.0042515),
    13: (-91.7492, -0.082185, -0.19686, 0.95345, -1.5238, 1.3137, -0.67857, 0.21077, -0.036331, 0.0026672),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.1, None),  # 1
    (2.1134, 0.7262, 1.53),
    (-971.5254, 0.2023, None),
    (2.3939, 0.2, 1.61),
    (1.1957, 0.1388, None),  # 5
    (2.1671, 0.9196, 1.53),
    (4.8615, 1.2952, None),
    (-3.1867, 0.2768, 1.53),
    (-1.5028, 0.0682, None),
    (-5.3365, 0.3579, 1.61),  # 10
    (3.5997, 0.1486, None),
    (-3.7898, 0.2, 1.53),
    (-3.8321, 0.4042, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.922189, None),  # 15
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

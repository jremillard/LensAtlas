"""Miniature camera lens, 8 elements, 3.92 mm, f/1.67. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-24.2325, 0.019155, -0.030281, -0.062878, 0.23954, -0.33188, 0.25534, -0.1144, 0.027876, -0.0028524),
    2: (-34.2339, 0.052242, -0.21047, 0.30123, -0.11372, -0.22163, 0.35965, -0.2353, 0.075409, -0.009694),
    3: (-14.7366, 0.25856, -0.59925, 0.97569, -1.0807, 0.74872, -0.31934, 0.081641, -0.011484, 0.00068371),
    4: (-18.08, 0.047956, -0.28853, 0.41652, -0.48263, 0.43311, -0.24452, 0.079831, -0.013829, 0.00098599),
    5: (-16.5236, 0.013837, -0.1672, 0.22831, -0.31904, 0.4311, -0.3202, 0.11633, -0.018203, 0.00071709),
    6: (81.7287, -0.10815, 0.31744, -0.86226, 1.3033, -1.1341, 0.58255, -0.17408, 0.027969, -0.0018683),
    7: (41.9309, -0.087997, 0.25637, -0.51679, 0.2553, 0.58093, -1.0765, 0.77702, -0.26795, 0.036312),
    8: (-14.9184, 0.063815, -0.02174, 0.064124, -0.32217, 0.57648, -0.49615, 0.21965, -0.043639, 0.0022187),
    9: (-95.9807, -0.065665, 0.077273, -0.16052, 0.30877, -0.39477, 0.30352, -0.13305, 0.030492, -0.0028311),
    10: (1.9642, -0.087564, -0.012716, 0.065301, -0.13739, 0.18767, -0.15576, 0.075414, -0.019151, 0.0019542),
    11: (-27.3427, 0.017679, 0.05217, -0.20525, 0.267, -0.2351, 0.13937, -0.052957, 0.011488, -0.0010605),
    12: (-99.0, 0.065439, -0.072445, 0.032449, -0.033709, 0.023808, -0.0084522, 0.0015819, -0.00015072, 5.7844e-06),
    13: (-30.624, 0.19592, -0.40604, 0.42815, -0.35988, 0.20495, -0.073264, 0.015898, -0.0019257, 0.00010014),
    14: (-72.1303, 0.086989, -0.11058, 0.02862, 0.006348, -0.0059882, 0.0017428, -0.00026466, 2.0906e-05, -6.7619e-07),
    15: (-6.8935, -0.20609, 0.047439, 0.011876, -0.0081997, 0.0018684, -0.00022369, 1.4318e-05, -4.1772e-07, 2.7481e-09),
    16: (-3.4476, -0.16889, 0.088233, -0.03353, 0.0092292, -0.0017715, 0.00022574, -1.7918e-05, 7.9209e-07, -1.4763e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (14.3756, 0.25, 1.64),  # 1
    (15.7635, 0.0401, None),
    (1.853, 0.3655, 1.55),
    (2.0964, 0.126, None),
    (2.3118, 0.5424, 1.55),  # 5
    (-13.874, 0.025, None),
    (9.2167, 0.26, 1.67),
    (2.809, 0.3744, None),
    (11.0344, 0.4384, 1.65),
    (12.4916, 0.2839, None),  # 10
    (5.686, 0.346, 1.55),
    (156.21, 0.1302, None),
    (8.1633, 0.3723, 1.65),
    (4.4758, 0.1, None),
    (1.3573, 0.5407, 1.55),  # 15
    (1.1231, 0.275, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.6506, None),  # 18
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[12]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[14]
out["f_element8"] = focal_length(build([(radius, thickness, index), (ROWS[15][0], 0.0, None)], first=15))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
print(json.dumps(out))

"""Miniature camera lens, 7 elements, 3.96 mm, f/1.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (0.7042, -0.017623, 0.018009, -0.057952, 0.067672, -0.050504, 0.019677, -0.0041854, 0.0),
    2: (-9.9307, -0.11933, 0.066108, 0.038538, -0.1068, 0.081049, -0.029779, 0.0044199, 0.0),
    3: (-28.7497, 0.036187, -0.28748, 0.59414, -0.66102, 0.43582, -0.15445, 0.023359, 0.0),
    4: (2.4996, -0.075562, -0.056376, 0.21198, -0.33878, 0.34266, -0.19901, 0.054114, 0.0),
    5: (88.6854, -0.045818, 0.026956, -0.21019, 0.4299, -0.53343, 0.34583, -0.092427, 0.0),
    6: (-5.5342, -0.075511, -0.055891, 0.070163, -0.20271, 0.22038, -0.092845, 0.010641, 0.0),
    7: (1.0658, 0.12126, -0.31526, 0.63011, -0.98173, 0.99087, -0.52445, 0.11614, 0.0),
    8: (2.0062, 0.02819, -0.036283, 0.10001, -0.19355, 0.19053, -0.090831, 0.017509, 0.0),
    9: (1.7837, -0.19623, 0.20525, -0.19789, 0.13238, -0.067511, 0.020539, -0.0025392, 0.0),
    10: (2.0974, -0.12179, 0.0068942, 0.038296, -0.030984, 0.0057298, 0.0013514, -0.00037997, 0.0),
    11: (-30.4237, 0.089011, -0.05458, -0.01967, 0.039891, -0.029454, 0.0091829, -0.00098868, 0.0),
    12: (-8.1272, 0.08638, 0.0016721, -0.01149, -0.011601, 0.0081805, -0.0017162, 0.00012075, 0.0),
    13: (99.0, -0.18056, 0.10156, -0.051661, 0.022536, -0.0061666, 0.00096722, -8.0352e-05, 2.7512e-06),
    14: (-6.7572, -0.10782, 0.057877, -0.024334, 0.0069631, -0.0012864, 0.00014585, -9.0943e-06, 2.3562e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8442, 0.6503, 1.55),  # 1
    (3.7201, 0.0615, None),
    (2.5969, 0.25, 1.75),
    (2.524, 0.3395, None),
    (14.0085, 0.4399, 1.55),  # 5
    (-10.682, 0.2078, None),
    (-1.7982, 0.25, 1.76),
    (-2.8526, 0.03, None),
    (2.962, 0.3726, 1.72),
    (3.8305, 0.332, None),  # 10
    (15.2232, 0.5106, 1.59),
    (-1.6806, 0.3027, None),
    (-133.5399, 0.3476, 1.54),
    (1.1934, 0.7866, None),
    (0.0, 0.21, 1.52),  # 15
    (0.0, 0.06, None),
    (0.0, -0.028438, None),  # 17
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
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[12]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
print(json.dumps(out))

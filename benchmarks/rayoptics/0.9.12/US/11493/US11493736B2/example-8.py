"""Miniature camera lens, 7 elements, 3.93 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (0.0, -0.044647, 0.054888, -0.018382, -9.3902e-05, 0.0010005, -0.0001215, 0.0, 0.0),
    2: (0.0, -0.17993, 0.28811, -0.22921, 0.066886, 0.00048514, -0.0021938, 0.0, 0.0),
    3: (0.0, -0.089586, 0.22761, -0.20049, 0.047948, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 0.16669, -0.11848, 0.087719, -0.049387, -0.00082646, 0.00549, 0.0, 0.0),
    5: (-9.8922, 0.14633, -0.36558, 0.22851, -0.0074655, -0.028392, 0.0056193, 0.0, 0.0),
    6: (-3.681, -0.052572, 0.084615, -0.16513, -0.2422, 0.5886, -0.2724, 0.0, 0.0),
    7: (7.1697, 0.11451, -0.013267, 0.62344, -1.8287, 2.1569, -0.95904, 0.0, 0.0),
    8: (-71.258, 0.034825, 0.057136, -0.27132, 1.162, -1.7763, 0.81667, 0.0, 0.0),
    9: (2.6564, -0.012201, 0.19865, -0.65162, 2.061, -2.5493, 1.2873, 0.0, 0.0),
    10: (2.4164, -0.26447, 0.68534, -1.4549, 2.6159, -2.4226, 0.88435, 0.0, 0.0),
    11: (22.3212, -0.37561, 0.84009, -1.8789, 3.4499, -3.6788, 2.098, -0.59884, 0.067206),
    12: (0.717, -0.043068, -0.030552, 0.31017, -0.69023, 0.91499, -0.65748, 0.23693, -0.033953),
    13: (-47.1804, -0.22015, 0.064567, 0.0001904, -0.0029901, 0.00049766, -1.9762e-05, -1.5996e-06, 1.0876e-07),
    14: (-8.0314, -0.10529, 0.03132, -0.007209, 0.001016, -7.9244e-05, 3.3327e-06, -7.029e-08, 5.7619e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.7882, 0.2102, 1.54),  # 1
    (1.9659, 0.0522, None),
    (1.9693, 0.3599, 1.55),
    (535.3866, 0.01, None),
    (1.5765, 0.21, 1.67),  # 5
    (1.2266, 0.0792, None),
    (3.2259, 0.3516, 1.54),
    (-172.36, 0.4483, None),
    (-1.6851, 0.27, 1.67),
    (-2.2718, 0.0462, None),  # 10
    (-5.3036, 0.4709, 1.55),
    (-2.0843, 0.9524, None),
    (2.9527, 0.42, 1.54),
    (1.2818, 0.4038, None),
    (0.0, 0.21, 1.52),  # 15
    (0.0, 0.4053, None),  # 16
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
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[12]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
print(json.dumps(out))

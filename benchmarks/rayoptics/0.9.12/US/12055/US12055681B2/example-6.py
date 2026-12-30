"""Miniature camera lens, 8 elements, 4.32 mm, f/1.32. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.6647, 0.0062497, 0.0058948, -0.011493, 0.014238, -0.011378, 0.0055957, -0.0016596, 0.00025511, -1.5154e-05),
    2: (-54.2436, -0.014352, 0.025038, -0.0097594, -0.025376, 0.036861, -0.023641, 0.0083275, -0.0015584, 0.00012084),
    3: (-43.0662, 0.098701, -0.27446, 0.44187, -0.49277, 0.3664, -0.17695, 0.053705, -0.009327, 0.00070583),
    4: (-5.8689, -0.020283, 0.048495, -0.085929, 0.11861, -0.14726, 0.13173, -0.073119, 0.02254, -0.0029161),
    5: (-1.6534, -0.011547, -0.004514, 0.087181, -0.26058, 0.38107, -0.32609, 0.16013, -0.041073, 0.0042648),
    6: (99.0, -0.0078778, -0.058973, 0.21384, -0.45162, 0.57896, -0.46536, 0.22575, -0.059913, 0.0066813),
    7: (-97.7633, -0.024313, -0.043686, 0.10133, -0.22946, 0.3139, -0.26901, 0.13988, -0.04016, 0.0048714),
    8: (85.0742, -0.010183, -0.080375, 0.20607, -0.36769, 0.3939, -0.26575, 0.11031, -0.025695, 0.0025688),
    9: (77.8741, 2.2094e-05, -0.16607, 0.32612, -0.29876, 0.10712, 0.030019, -0.04383, 0.015767, -0.0020052),
    10: (10.635, 0.066629, -0.54086, 1.0089, -1.1174, 0.79972, -0.37227, 0.10812, -0.017639, 0.0012256),
    11: (-9.6253, 0.14269, -0.3856, 0.50801, -0.45461, 0.26989, -0.10571, 0.025703, -0.0034131, 0.00018403),
    12: (-15.3587, 0.080786, -0.14692, 0.12917, -0.078949, 0.031847, -0.0083703, 0.0013843, -0.00013048, 5.3174e-06),
    13: (-1.9675, -0.10291, 0.058547, -0.028067, 0.0010445, 0.0045142, -0.001894, 0.00034173, -2.8856e-05, 8.9965e-07),
    14: (-95.9546, -0.00618, 0.022405, 0.0051669, -0.022762, 0.014703, -0.0044887, 0.00072986, -6.0987e-05, 2.0631e-06),
    15: (-12.0286, -0.38784, 0.30451, -0.16059, 0.063836, -0.017314, 0.002971, -0.00030605, 1.727e-05, -4.1101e-07),
    16: (-5.6035, -0.19921, 0.1429, -0.074573, 0.027005, -0.0067466, 0.0011428, -0.00012423, 7.7248e-06, -2.0681e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.1902, 0.8192, 1.55),  # 1
    (7.5179, 0.1213, None),
    (2.7217, 0.24, 1.67),
    (1.9034, 0.2643, None),
    (4.4577, 0.4469, 1.55),  # 5
    (-800.0, 0.2636, None),
    (175.5418, 0.26, 1.67),
    (14.7219, 0.2802, None),
    (14.3021, 0.2852, 1.67),
    (9.8009, 0.1501, None),  # 10
    (2.5808, 0.3, 1.66),
    (2.1255, 0.1234, None),
    (2.5472, 0.5, 1.55),
    (-46.7686, 0.2728, None),
    (2.2259, 0.3375, 1.55),  # 15
    (1.1363, 0.2189, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.598, None),  # 18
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
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[12]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[14]
out["f_element8"] = focal_length(build([(radius, thickness, index), (ROWS[15][0], 0.0, None)], first=15))
print(json.dumps(out))

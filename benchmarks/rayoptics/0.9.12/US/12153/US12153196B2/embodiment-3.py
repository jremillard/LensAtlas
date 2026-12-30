"""Miniature camera lens, 8 elements, 3.57 mm, f/1.47. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.7991, 0.044219, -0.086349, 0.32577, -0.73139, 0.99168, -0.83027, 0.41798, -0.11681, 0.013946),
    2: (-28.7555, -0.00080925, 0.14955, -0.76867, 1.4873, -1.6375, 1.1006, -0.44645, 0.10023, -0.009544),
    3: (-14.8124, -0.11965, 0.5915, -1.7256, 2.7858, -2.6003, 1.3514, -0.30585, -0.013871, 0.012961),
    4: (4.8034, -0.091233, 0.14923, 0.44456, -3.21, 7.5154, -9.3773, 6.6189, -2.4749, 0.37972),
    5: (-67.468, 0.33497, -1.5167, 4.8658, -11.45, 17.997, -18.716, 12.419, -4.7086, 0.76761),
    6: (-10.2099, -0.22112, 0.77056, -1.7848, 1.8652, 0.0089129, -2.8529, 3.8314, -2.1684, 0.46014),
    7: (-1.9032, -0.16877, 0.33297, -0.91715, 2.2937, -4.333, 4.8779, -3.0185, 0.93518, -0.10856),
    8: (82.3097, -0.2779, 0.72073, -1.3333, 2.5557, -4.4743, 4.9935, -3.1725, 1.0543, -0.1413),
    9: (-8.0647, -0.31188, 1.663, -4.3415, 8.0303, -11.07, 10.488, -6.2577, 2.1026, -0.30348),
    10: (11.7907, -0.19511, 1.5805, -4.0726, 6.1674, -6.115, 3.9984, -1.6578, 0.39229, -0.039975),
    11: (0.5389, -0.41131, 1.5965, -3.9644, 6.4566, -7.1797, 5.3421, -2.5318, 0.686, -0.080136),
    12: (-87.0978, -0.31094, 0.58496, -1.0021, 1.2618, -1.2432, 0.90972, -0.44417, 0.12548, -0.015192),
    13: (-25.9175, 0.1078, -0.45623, 0.76325, -0.87681, 0.54457, -0.14109, -0.015086, 0.016059, -0.0024382),
    14: (-25.1478, 0.029618, 0.039894, -0.11973, 0.098758, -0.042716, 0.010625, -0.0014989, 0.00010721, -2.7082e-06),
    15: (-13.9119, -0.4266, 0.43008, -0.31188, 0.18129, -0.076154, 0.020852, -0.0034672, 0.0003163, -1.2118e-05),
    16: (-6.6397, -0.20119, 0.17196, -0.11297, 0.050808, -0.01517, 0.0029213, -0.00034551, 2.2678e-05, -6.2931e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.7596, 0.633, 1.547),  # 1
    (2.88, 0.0652, None),
    (3.1986, 0.2001, 1.668),
    (3.1562, 0.1835, None),
    (2.2224, 0.2112, 1.547),  # 5
    (1.9911, 0.1241, None),
    (2.8656, 0.5016, 1.547),
    (-11.5581, 0.1004, None),
    (-2.5317, 0.2251, 1.658),
    (-5.2274, 0.1338, None),  # 10
    (6.8847, 0.3461, 1.658),
    (2.0726, 0.0859, None),
    (1.3511, 0.6368, 1.621),
    (5.9534, 0.3713, None),
    (3.3358, 0.3251, 1.537),  # 15
    (1.3185, 0.1964, None),
    (0.0, 0.11, 1.517),
    (0.0, 0.3604, None),  # 18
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
radius, thickness, index = ROWS[14]
out["f_element8"] = focal_length(build([(radius, thickness, index), (ROWS[15][0], 0.0, None)], first=15))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
print(json.dumps(out))

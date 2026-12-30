"""Miniature camera lens, 8 elements, 4.42 mm, f/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0853, 0.0008563, 0.005572, -0.01489, 0.016988, -0.00453, -0.01162, 0.01338, -0.00601, 0.000988),
    2: (99.0, 0.015933, -0.14229, 0.47764, -0.92747, 1.1531, -0.93472, 0.47628, -0.13829, 0.017434),
    3: (-89.4558, -0.010073, -0.14847, 0.55272, -1.0512, 1.3039, -1.068, 0.55657, -0.16661, 0.021763),
    4: (3.994, -0.066346, -0.01988, 0.03956, 0.23822, -0.92562, 1.5878, -1.4968, 0.75461, -0.15958),
    5: (99.0, -0.038461, -0.06048, -0.09299, 0.63803, -1.632, 2.4539, -2.1889, 1.0644, -0.21824),
    6: (23.5623, 0.14135, -0.78212, 0.83973, 0.48283, -2.0304, 2.0938, -1.0234, 0.21919, -0.00929),
    7: (47.5533, 0.14998, -0.66357, 0.48319, 1.1608, -3.003, 3.1274, -1.7714, 0.54746, -0.074),
    8: (-99.0, -0.083408, 0.008112, 0.21126, -0.52408, 0.34898, 0.23214, -0.47792, 0.26857, -0.05408),
    9: (26.5777, -0.062586, -0.14269, 0.55943, -0.72521, -0.02969, 1.0666, -1.1854, 0.55803, -0.10098),
    10: (83.316, 0.052107, -0.33103, 0.75037, -1.0933, 1.0502, -0.65714, 0.25809, -0.05887, 0.006302),
    11: (27.131, 0.098752, -0.3281, 0.45329, -0.43335, 0.25153, -0.08021, 0.009575, 0.000345, 0.0),
    12: (16.5052, 0.09992, -0.24781, 0.2887, -0.23045, 0.1195, -0.0387, 0.007098, -0.00056, 0.0),
    13: (-99.0, 0.060715, -0.16657, 0.14035, -0.08294, 0.031086, -0.00701, 0.000866, -4.5e-05, 0.0),
    14: (-71.4297, 0.043666, -0.08364, 0.054356, -0.02425, 0.007122, -0.00126, 0.00012, -4.6e-06, 0.0),
    15: (-9.2498, -0.19109, 0.091599, -0.03655, 0.012555, -0.00295, 0.000417, -3.2e-05, 9.95e-07, 0.0),
    16: (-0.7979, -0.21943, 0.10543, -0.04353, 0.012819, -0.00247, 0.000293, -1.9e-05, 5.36e-07, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8881, 0.75, 1.55),  # 1
    (508.6413, 0.031, None),
    (8.2332, 0.23, 1.65),
    (2.9519, 0.3406, None),
    (22.1811, 0.3741, 1.55),  # 5
    (-5.9828, 0.025, None),
    (-9.2259, 0.1717, 1.55),
    (-40.1694, 0.0977, None),
    (-13.5, 0.2974, 1.66),
    (-12.5, 0.2159, None),  # 10
    (9.9607, 0.472, 1.55),
    (11.4253, 0.2659, None),
    (8.9209, 0.6254, 1.65),
    (4.9204, 0.1707, None),
    (2.7283, 0.5864, 1.54),  # 15
    (1.6661, 0.3438, None),
    (0.0, 0.1155, 1.52),
    (0.0, 0.321, None),  # 18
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

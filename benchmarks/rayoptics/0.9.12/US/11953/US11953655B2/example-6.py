"""Miniature camera lens, 7 elements, 4.15 mm, f/1.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0581, -0.0043053, 0.012721, -0.032213, 0.047849, -0.043885, 0.024954, -0.008595, 0.0016476, -0.0001358),
    2: (-1.0416, -0.034072, 0.17869, -0.33711, 0.381, -0.27739, 0.12938, -0.036699, 0.0055851, -0.00033087),
    3: (0.4118, -0.12974, 0.37301, -0.67786, 0.7709, -0.57926, 0.28428, -0.086604, 0.014609, -0.0010143),
    4: (0.0449, -0.1088, 0.18774, -0.28227, 0.25344, -0.13264, 0.028498, 0.0058527, -0.0051396, 0.0010313),
    5: (1.0135, -0.006001, 0.050026, -0.045896, 0.029929, 0.016735, -0.039655, 0.028341, -0.010089, 0.0015464),
    6: (25.0, -0.0025466, -0.060341, 0.28644, -0.69604, 1.0823, -1.0507, 0.62252, -0.20407, 0.028519),
    7: (-100.0, -0.061196, -0.059983, 0.1456, -0.35426, 0.57086, -0.60398, 0.39926, -0.14773, 0.023165),
    8: (-44.4561, -0.02257, -0.22841, 0.51436, -0.78774, 0.71369, -0.3875, 0.12709, -0.024163, 0.0021393),
    9: (-80.4026, 0.020443, -0.44474, 1.0463, -1.3273, 0.95304, -0.38939, 0.085527, -0.0084382, 0.0001838),
    10: (-55.6175, 0.03434, -0.63017, 1.2588, -1.34, 0.86358, -0.34621, 0.084355, -0.011426, 0.00065911),
    11: (-33.8418, 0.22861, -0.62447, 0.78815, -0.62374, 0.328, -0.1151, 0.025473, -0.0031572, 0.00016518),
    12: (-11.4835, 0.16067, -0.18801, 0.039791, 0.065303, -0.05726, 0.020967, -0.0040578, 0.00040745, -1.6764e-05),
    13: (-100.0, -0.087896, -0.11041, 0.13014, -0.059094, 0.015356, -0.0024754, 0.0002457, -1.3798e-05, 3.36e-07),
    14: (-0.5335, -0.20054, 0.075709, -0.013838, -0.0017509, 0.0015661, -0.00037887, 4.6968e-05, -2.9992e-06, 7.782e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.3748, 0.746, 1.81),  # 1
    (7.6745, 0.04, None),
    (3.3903, 0.24, 1.67),
    (1.7461, 0.1847, None),
    (4.0685, 0.507, 1.55),  # 5
    (30.1448, 0.3709, None),
    (180.0662, 0.3859, 1.55),
    (154.4671, 0.205, None),
    (-400.0, 0.25, 1.67),
    (10.9997, 0.2256, None),  # 10
    (3.8667, 0.5958, 1.55),
    (-2.7902, 0.3692, None),
    (-5.6659, 0.3169, 1.54),
    (2.2415, 0.368, None),
    (0.0, 0.11, 1.52),  # 15
    (0.0, 0.4, None),  # 16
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
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
print(json.dumps(out))

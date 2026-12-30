"""Miniature camera lens, 8 elements, 3.77 mm, f/1.73. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.6315, -0.00517, 0.016806, -0.12014, 0.38902, -0.70248, 0.75836, -0.48662, 0.17199, -0.02601),
    2: (9.8593, -0.01669, -0.03333, 0.070732, -0.09542, 0.01735, 0.16496, -0.24884, 0.15099, -0.03449),
    3: (-80.0, 0.007721, -0.1085, 0.05748, 0.33009, -1.0493, 1.5426, -1.2545, 0.54228, -0.09719),
    4: (-99.0, -0.07794, -0.15561, 0.38736, -0.44967, 0.26045, -0.02647, -0.05489, 0.028148, -0.00405),
    5: (-0.3856, -0.15063, -0.16668, 0.27104, -0.35313, 0.49043, -0.58479, 0.43739, -0.17079, 0.026097),
    6: (-0.1074, -0.06193, -0.15597, 0.20036, -0.14328, 0.094304, -0.09448, 0.075043, -0.02976, 0.004466),
    7: (-16.8195, 0.011337, -0.0121, 0.030482, -0.08233, 0.14007, -0.14252, 0.079861, -0.02261, 0.002524),
    8: (0.0345, 0.004212, 0.041547, -0.07533, 0.084345, -0.05516, 0.024583, -0.00906, 0.002519, -0.00033),
    9: (-8.4905, -0.03542, 0.037337, -0.03458, 0.005867, 0.029425, -0.03278, 0.015785, -0.00373, 0.000351),
    10: (-37.5111, -0.1229, 0.10377, -0.06524, -0.00208, 0.042466, -0.03545, 0.014226, -0.00292, 0.000246),
    11: (0.4709, -0.15856, 0.060693, -0.06663, 0.062605, -0.03965, 0.016186, -0.00445, 0.000794, -6.7e-05),
    12: (0.0096, -0.09736, -0.01675, 0.022066, -0.0024, -0.00668, 0.004355, -0.00126, 0.000185, -1.1e-05),
    13: (1.8007, -0.0422, 0.092334, -0.12655, 0.10109, -0.05718, 0.021484, -0.00492, 0.000611, -3.1e-05),
    14: (80.0, -0.0235, 0.068214, -0.05773, 0.02402, -0.00545, 0.000654, -3.4e-05, -1.9e-07, 5.81e-08),
    15: (0.3746, -0.07735, 0.034473, 0.008156, -0.00754, 0.001965, -0.00027, 2.08e-05, -8.7e-07, 1.56e-08),
    16: (-8.6327, -0.05063, 0.009484, 0.004893, -0.00338, 0.000894, -0.00013, 1.08e-05, -4.8e-07, 9.02e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.386, 0.4441, 1.59),  # 1
    (5.0939, 0.1971, None),
    (-99.9897, 0.2, 1.49),
    (28.0251, 0.1, None),
    (2.802, 0.2437, 1.76),  # 5
    (2.7999, 0.35, None),
    (-10.0864, 0.7629, 1.62),
    (-1.8165, 0.1, None),
    (-4.6132, 0.521, 1.69),
    (-5.0066, 0.1, None),  # 10
    (2.849, 0.2, 1.7),
    (2.1365, 0.7771, None),
    (9.3967, 0.2863, 1.55),
    (100.0, 0.3734, None),
    (-4.6656, 0.2, 1.65),  # 15
    (3.6706, 0.2145, None),
    (0.0, 0.2, 1.52),
    (0.0, 0.0811, None),  # 18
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

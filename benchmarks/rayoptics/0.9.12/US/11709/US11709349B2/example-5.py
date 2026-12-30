"""Miniature camera lens, 6 elements, 5.99 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.29  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0665, -0.00779, -0.00922, 0.027569, -0.09255, 0.16847, -0.1861, 0.12211, -0.0441, 0.006803),
    3: (-0.5679, 0.037613, -0.01436, 0.029491, -0.08099, 0.13471, -0.14459, 0.10114, -0.01139, 0.007554),
    4: (-99.0, 0.036654, 0.032157, -0.01324, -0.0263, 0.006058, 0.048199, -0.05758, 0.025704, -0.00388),
    5: (5.9695, 0.018967, 0.083387, -0.11918, 0.46046, -1.2867, 2.0701, -1.9084, 0.91887, -0.17786),
    6: (-99.0, 0.059561, 0.078644, 0.43328, -2.3422, 6.8071, -11.902, 12.558, -7.3445, 1.8419),
    7: (-7.4593, -0.002, 0.15041, -0.44877, 1.9505, -6.0121, 11.77, -13.872, 9.0426, -2.4903),
    8: (-3.1541, -0.19994, -0.26881, 1.1538, -5.6951, 16.105, -28.49, 30.071, -17.769, 4.6399),
    9: (9.0783, -0.12711, -0.2453, 0.81901, -2.1894, 5.1341, -8.7158, 8.8454, -4.7476, 1.0457),
    10: (3.177, 0.03257, -0.19713, 0.64248, -0.73839, 0.73161, -1.6678, 2.4144, -1.555, 0.36669),
    11: (9.0005, 0.048358, -0.05442, 0.21369, -0.4118, 0.40612, -0.23129, 0.077085, -0.01398, 0.001065),
    12: (-30.6385, -0.0683, 0.024627, -0.00163, -0.00131, 0.00086, -0.00032, 6.6e-05, -7e-06, 3.02e-07),
    13: (20.0714, -0.06322, 0.006718, 0.000708, -0.00017, -0.00055, 0.000354, -0.0001, 1.41e-05, -7.9e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.5524, None),  # 1
    (1.6028, 0.8726, 1.55),
    (-7.0738, 0.0747, None),
    (-1233.07, 0.2365, 1.67),
    (3.546, 0.4578, None),  # 5
    (40.0919, 0.2204, 1.55),
    (5.0276, 0.5367, None),
    (-10.5862, 0.3785, 1.65),
    (-3.9214, 0.0862, None),
    (-2.2872, 0.2125, 1.55),  # 10
    (-9.9072, 0.9107, None),
    (-4.941, 0.6662, 1.55),
    (-13.0148, 0.2521, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.3951, None),  # 15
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
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
print(json.dumps(out))

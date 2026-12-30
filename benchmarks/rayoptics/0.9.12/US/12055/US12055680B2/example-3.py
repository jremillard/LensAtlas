"""Miniature camera lens, 7 elements, 4.69 mm, f/1.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.2026, 0.003478, 0.000638, 0.000176, -0.0033, 0.004107, -0.00237, 0.000737, -0.00012, 7.97e-06),
    2: (1.2477, -0.01423, 0.062619, -0.11766, 0.12861, -0.09078, 0.041384, -0.01166, 0.00184, -0.00012),
    3: (-10.1054, 0.030732, -0.01004, -0.03491, 0.053395, -0.04212, 0.020489, -0.00603, 0.000979, -6.7e-05),
    4: (-3.4302, -0.01199, 0.028524, -0.02328, 0.007277, 0.001571, -0.00196, 0.000775, -0.00019, 2.11e-05),
    5: (-0.6291, -0.03051, 0.06393, -0.14012, 0.20743, -0.19005, 0.10775, -0.03665, 0.006852, -0.00054),
    6: (-82.0803, -0.00012, -0.01422, 0.008902, -0.00082, -0.00928, 0.013365, -0.0085, 0.002638, -0.00032),
    7: (86.5462, -0.06413, 0.07021, -0.24396, 0.42943, -0.46105, 0.30995, -0.12611, 0.028328, -0.0027),
    8: (99.0, 0.020408, -0.23956, 0.51131, -0.7033, 0.59674, -0.31103, 0.097703, -0.01705, 0.001274),
    9: (-97.1125, 0.10925, -0.34817, 0.67668, -0.80516, 0.58684, -0.26598, 0.073185, -0.01122, 0.000738),
    10: (-85.9154, 0.052111, -0.32373, 0.5664, -0.55239, 0.32801, -0.12185, 0.027591, -0.00346, 0.000184),
    11: (-1.1012, 0.004791, -0.15425, 0.20738, -0.18204, 0.10154, -0.03588, 0.007738, -0.00092, 4.58e-05),
    12: (-84.1745, 0.081813, -0.05303, 0.002673, 0.008546, -0.0046, 0.001221, -0.00018, 1.49e-05, -5e-07),
    13: (-2.0854, -0.31682, 0.22491, -0.12711, 0.051282, -0.01344, 0.002232, -0.00023, 1.3e-05, -3.2e-07),
    14: (-5.7024, -0.136, 0.07683, -0.03447, 0.010176, -0.00186, 0.000213, -1.5e-05, 6.04e-07, -1.1e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.4837, 0.9777, 1.55),  # 1
    (6.3344, 0.0337, None),
    (2.005, 0.2618, 1.68),
    (1.451, 0.2621, None),
    (2.7645, 0.7754, 1.54),  # 5
    (8.1682, 0.4673, None),
    (42.7661, 0.4569, 1.54),
    (-23.9981, 0.0774, None),
    (-15.6164, 0.3, 1.68),
    (26.0572, 0.0883, None),  # 10
    (2.5494, 0.5744, 1.62),
    (4.0489, 0.3571, None),
    (2.1799, 0.464, 1.54),
    (1.5196, 0.2533, None),
    (0.0, 0.11, 1.52),  # 15
    (0.0, 0.6824, None),  # 16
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

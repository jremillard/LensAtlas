"""Miniature camera lens, 8 elements, 3.88 mm, f/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.2916, -0.00992, 0.023219, -0.14075, 0.42585, -0.75375, 0.79729, -0.49667, 0.16598, -0.02276),
    2: (8.389, -0.02246, -0.07201, 0.37154, -1.1638, 2.2815, -2.8187, 2.1246, -0.89317, 0.16064),
    3: (-80.0, -0.07179, -0.06311, 0.085277, -0.1876, 0.57136, -1.0405, 1.0193, -0.5157, 0.10692),
    4: (-6.1248, -0.05565, -0.17299, 0.42793, -0.63286, 0.66666, -0.5712, 0.37843, -0.16021, 0.030516),
    5: (2.8199, -0.16281, -0.12739, 0.34505, -0.33309, -0.03251, 0.36711, -0.34579, 0.14405, -0.02381),
    6: (-0.0947, -0.14197, -0.07604, 0.28741, -0.42081, 0.36511, -0.20119, 0.071449, -0.01526, 0.001501),
    7: (-0.7036, 0.012552, -0.02217, 0.028051, -0.02961, 0.039039, -0.05323, 0.040122, -0.01436, 0.00195),
    8: (0.0202, -0.00106, 0.060541, -0.08666, 0.081271, -0.04497, 0.012991, -0.00146, 0.000106, -5.4e-05),
    9: (-1.6319, -0.05667, 0.093043, -0.12062, 0.1123, -0.07362, 0.032966, -0.00957, 0.001636, -0.00013),
    10: (-6.78, -0.07306, 0.044646, -0.06345, 0.070056, -0.05319, 0.027063, -0.00887, 0.001691, -0.00014),
    11: (0.6879, -0.12031, 0.04526, -0.07356, 0.07947, -0.05398, 0.023631, -0.00668, 0.001118, -8.4e-05),
    12: (0.0133, -0.12877, 0.050322, -0.05864, 0.054255, -0.03238, 0.012108, -0.0028, 0.000369, -2.1e-05),
    13: (-8.1192, -0.02425, -0.0049, -0.00326, -0.00144, 0.002069, -0.00116, 0.000417, -9.2e-05, 8.56e-06),
    14: (6.9902, 0.004408, -0.00899, 0.000786, 0.000855, -0.00035, 5.37e-05, -3.1e-06, -3.6e-08, 7.42e-09),
    15: (0.0872, -0.07112, 0.048815, -0.01062, 0.000656, 0.000123, -2.7e-05, 2.25e-06, -8.7e-08, 1.26e-09),
    16: (-17.1094, -0.0509, 0.024782, -0.00677, 0.000978, -6.2e-05, -2.4e-06, 7.23e-07, -4.7e-08, 1.05e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.6218, 0.3072, 1.59),  # 1
    (5.9103, 0.3302, None),
    (-92.679, 0.2, 1.49),
    (-5.2786, 0.1, None),
    (3.9373, 0.2, 1.76),  # 5
    (2.2358, 0.333, None),
    (-6.8841, 0.6568, 1.62),
    (-1.7717, 0.1, None),
    (-4.3509, 0.3854, 1.69),
    (-4.3539, 0.1, None),  # 10
    (2.6157, 0.2, 1.7),
    (2.1086, 0.9575, None),
    (4.1202, 0.3227, 1.55),
    (8.5977, 0.5786, None),
    (-4.2509, 0.2, 1.65),  # 15
    (3.7677, 0.211, None),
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

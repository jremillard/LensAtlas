"""Miniature camera lens, 7 elements, 4.05 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (0.0, -0.060469, 0.080459, -0.00395, -0.03645, 0.028983, -0.0072876, 0.0, 0.0),
    2: (0.0, -0.1639, 0.022669, 0.23945, -0.30206, 0.17745, -0.042939, 0.0, 0.0),
    3: (0.0, 0.052639, -0.08438, -0.0077511, 0.0029541, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 0.35492, -0.31106, -0.21953, 0.46367, -0.27488, 0.060482, 0.0, 0.0),
    5: (-10.6328, 0.23776, -0.70185, 0.61012, -0.062523, -0.21263, 0.10008, 0.0, 0.0),
    6: (-3.2307, -0.15164, 0.46193, -1.5916, 2.4903, -1.9563, 0.63906, 0.0, 0.0),
    7: (6.1443, 0.13867, 0.026715, 0.11207, -1.03, 1.7387, -0.99828, 0.0, 0.0),
    8: (99.0, 0.076425, 0.045213, 0.16506, -0.37955, 0.65006, -0.7039, 0.0, 0.0),
    9: (2.717, 0.057478, 0.095467, 0.048182, -0.3685, 0.79399, -0.5953, 0.0, 0.0),
    10: (2.6379, -0.52602, 2.6836, -6.8906, 10.421, -8.2597, 2.6247, 0.0, 0.0),
    11: (18.8801, -0.74335, 3.3248, -8.9482, 15.149, -15.546, 9.7528, -3.8154, 0.78787),
    12: (0.1378, -0.043977, -0.034642, 0.42942, -1.0501, 1.4192, -1.0333, 0.38009, -0.056099),
    13: (-3.8959, -0.30238, 0.17992, -0.083875, 0.029178, -0.0065476, 0.00088049, -6.4574e-05, 1.9865e-06),
    14: (-5.7234, -0.14828, 0.085166, -0.038878, 0.011855, -0.0023457, 0.00028257, -1.8279e-05, 4.7383e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (4.756, 0.21, 1.54),  # 1
    (2.6072, 0.01, None),
    (1.8529, 0.3418, 1.55),
    (37.7521, 0.01, None),
    (1.393, 0.21, 1.67),  # 5
    (1.0872, 0.0964, None),
    (2.7203, 0.3326, 1.54),
    (43.7113, 0.4319, None),
    (-1.7709, 0.27, 1.67),
    (-2.4617, 0.01, None),  # 10
    (-4.6401, 0.4267, 1.55),
    (-2.1233, 1.1022, None),
    (3.0473, 0.42, 1.54),
    (1.3787, 0.4131, None),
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

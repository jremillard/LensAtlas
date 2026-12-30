"""Miniature camera lens, 6 elements, 4.22 mm, f/1.73. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-9.0852, 0.18388, -0.14572, 0.11171, -0.02705, -0.02925, 0.017485, 0.009696, -0.01077, 0.002467),
    3: (36.1488, -0.05908, 0.035846, 0.12928, -0.5015, 0.86281, -0.86137, 0.49907, -0.15314, 0.018809),
    4: (-2.2859, -0.08324, 0.14411, -0.18849, 0.34867, -0.65443, 0.85022, -0.67041, 0.29049, -0.05281),
    5: (-20.5985, 0.017734, 0.010331, 0.16163, -0.48858, 0.71108, -0.53231, 0.16354, 0.016389, -0.01384),
    6: (-98.8581, -0.07179, 0.11153, -0.50724, 1.2876, -2.2317, 2.4756, -1.6599, 0.59485, -0.08355),
    7: (-73.5013, -0.12076, 0.18995, -0.43604, 0.61388, -0.5645, 0.29759, -0.0593, -0.01527, 0.007155),
    8: (-58.1849, -0.10252, -0.07665, 0.19987, -0.17155, -0.00646, 0.12358, -0.09484, 0.030667, -0.00378),
    9: (-27.4744, -0.0481, -0.12008, 0.25015, -0.26695, 0.17762, -0.07404, 0.018631, -0.00258, 0.00015),
    10: (69.1331, -0.03205, -0.00841, 0.00633, 0.00784, -0.0078, 0.002888, -0.00054, 5.11e-05, -1.9e-06),
    11: (-5.756, -0.10857, 0.07412, -0.04161, 0.012312, 0.00125, -0.00179, 0.000462, -5.2e-05, 2.21e-06),
    12: (-1.8328, -0.10972, 0.046641, -0.01339, 0.003227, -0.00057, 6.64e-05, -4.8e-06, 1.92e-07, -3.3e-09),
    13: (-7.5837, -0.06085, 0.024435, -0.00732, 0.001547, -0.00023, 2.43e-05, -1.6e-06, 6.43e-08, -1.1e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.4773, None),  # 1
    (1.8208, 0.6933, 1.55),
    (8.5389, 0.0688, None),
    (8.6377, 0.2352, 1.67),
    (3.8841, 0.4676, None),  # 5
    (15.8546, 0.3488, 1.65),
    (19.2219, 0.2596, None),
    (3.113, 0.235, 1.67),
    (2.3104, 0.1993, None),
    (103.8911, 1.0016, 1.55),  # 10
    (-1.5592, 0.6669, None),
    (-6.803, 0.4042, 1.54),
    (1.85, 0.3499, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.3098, None),  # 15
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

"""Microscope objective for a close object, 10 elements, 5.6 mm, magnification 2.54, NA 0.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.28  # no value depends on it
DISTANCE = 3.4832  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    4: (-2.346, -0.000547816, -1.852e-05, -1.11713e-06),
    5: (-4.656, -0.00145735, 0.000126259, -9.07838e-07),
    6: (-0.427, -0.0137657, 0.00104387, -0.000143077),
    7: (-1.871, 0.0108273, -0.000121053, -0.000109274),
    9: (-1.286, -0.000936741, 0.000567573, 9.10428e-05),
    10: (-2.245, -0.00460559, 0.000895601, 6.69421e-06),
    11: (-934.669, -0.0182784, 0.00213051, -0.000114784),
    12: (-5.112, -0.000407687, -0.000469186, 0.000151357),
    13: (-0.526, -0.000338283, 3.66199e-05, 6.67864e-06),
    14: (-0.958, 0.000256611, -1.9795e-05, -3.52754e-07),
    15: (-0.461, -4.0673e-05, 6.44269e-06, -9.11321e-07),
    16: (-633.16, -0.00854163, 0.00077031, -2.24802e-05),
    17: (-9931.442, -0.00969825, 0.000938022, -3.70711e-05),
    18: (-3.263, -0.00349796, 0.000298375, -1.72732e-05),
    19: (0.012, -0.00275744, 0.000127065, -1.14029e-05),
    20: (-2.861, -0.00160534, 0.000189038, -1.72789e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (5.522, 3.32, 1.497),  # 1
    (-4.753, 0.7, 1.72047),
    (-6.534, 0.05, None),
    (-11.725, 1.03, 1.53368),
    (-2.515, 0.35, None),  # 5
    (2.408, 1.07, 1.58364),
    (1.032, 1.34, None),
    (0.0, -0.63, None),
    (2.834, 1.69, 1.497),
    (-7.273, 0.11, None),  # 10
    (-52.231, 0.42, 1.58364),
    (3.627, 2.78, None),
    (-10.317, 0.64, 1.53368),
    (-20.884, 0.43, None),
    (36.783, 0.98, 1.58364),  # 15
    (70.302, 0.36, None),
    (-113.857, 2.13, 1.53368),
    (-2.52, 0.73, None),
    (5.467, 1.41, 1.53368),
    (1.773, 3.0, None),  # 20
    (0.0, 0.3, 1.5164),
    (0.0, 2.68, None),  # 22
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[1]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[3]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[12]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[14]
out["f_element8"] = focal_length(build([(radius, thickness, index), (ROWS[15][0], 0.0, None)], first=15))
radius, thickness, index = ROWS[16]
out["f_element9"] = focal_length(build([(radius, thickness, index), (ROWS[17][0], 0.0, None)], first=17))
radius, thickness, index = ROWS[18]
out["f_element10"] = focal_length(build([(radius, thickness, index), (ROWS[19][0], 0.0, None)], first=19))
print(json.dumps(out))

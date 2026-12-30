"""Microscope objective for a close object, 11 elements, 2.8 mm, magnification 4.18, NA 0.74. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.14  # no value depends on it
DISTANCE = 0.6482  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.655, -0.000280796, -0.0096391, 0.00492454, 0.0),
    2: (5.942, -0.0118699, 0.000712983, -0.000153686, 0.0),
    3: (-0.447, -0.000197368, 6.28902e-05, -7.46102e-07, 0.0),
    4: (-16.463, 0.000448373, 0.000118444, -4.32048e-06, 0.0),
    5: (-2.743, -0.000697098, -3.36286e-05, 2.94162e-07, 0.0),
    6: (9.641, -0.000856705, -1.66634e-05, 4.35943e-06, 0.0),
    14: (-0.885, -0.000882094, -1.12042e-05, 6.24152e-07, 0.0),
    15: (-0.269, 0.000180079, -4.28347e-05, 9.77123e-07, 0.0),
    16: (-0.713, 0.00431675, -0.000271566, 3.38626e-06, 0.0),
    17: (-0.493, 0.0036075, -0.000195719, 2.2281e-06, 0.0),
    18: (-78.87, 0.0010892, -0.000297701, 1.06145e-05, -4.47403e-07),
    19: (-0.052, -0.000753657, -8.77181e-07, -1.92215e-06, 1.95988e-08),
    20: (-2.024, -0.00421997, 0.000126487, 1.39491e-05, -4.19985e-07),
    21: (-0.889, -0.0288436, 0.00304215, -0.000240665, 2.08658e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-3.798, 1.9, 1.53368),  # 1
    (-6.396, 0.05, None),
    (7.086, 2.06, 1.6349),
    (-9.324, 0.18, None),
    (3.43, 2.38, 1.497),  # 5
    (-13.065, 0.06, None),
    (-11.385, 1.9, 1.618),
    (-3.594, 0.5, 1.72047),
    (16.094, 0.33, None),
    (0.0, 0.33, None),  # 10
    (-16.057, 0.5, 1.72047),
    (5.835, 2.86, 1.618),
    (-8.69, 0.05, None),
    (6.232, 4.02, 1.497),
    (-9.315, 3.51, None),  # 15
    (-4.074, 3.92, 1.58364),
    (-8.282, 2.17, None),
    (-13.37, 2.21, 1.6349),
    (-7.76, 1.21, None),
    (3.535, 3.61, 1.53368),  # 20
    (1.476, 4.0, None),
    (0.0, 0.3, 1.5164),
    (0.0, 1.33, None),  # 23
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
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[7]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[11]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
radius, thickness, index = ROWS[13]
out["f_element8"] = focal_length(build([(radius, thickness, index), (ROWS[14][0], 0.0, None)], first=14))
radius, thickness, index = ROWS[15]
out["f_element9"] = focal_length(build([(radius, thickness, index), (ROWS[16][0], 0.0, None)], first=16))
radius, thickness, index = ROWS[17]
out["f_element10"] = focal_length(build([(radius, thickness, index), (ROWS[18][0], 0.0, None)], first=18))
radius, thickness, index = ROWS[19]
out["f_element11"] = focal_length(build([(radius, thickness, index), (ROWS[20][0], 0.0, None)], first=20))
print(json.dumps(out))

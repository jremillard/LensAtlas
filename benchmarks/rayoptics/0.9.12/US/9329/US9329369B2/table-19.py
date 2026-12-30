"""Microscope objective for a close object, 13 elements, 9.02 mm, magnification 1, NA 0.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.45  # no value depends on it
DISTANCE = 27.598  # of the object

ASPHERES = {  # surface: K, A4, A6
    5: (-0.985, -4.5814e-06, 0.0),
    8: (0.0, 3.12616e-05, 0.0),
    16: (-0.579, -0.000117288, 0.0),
    17: (0.0, -4.12749e-05, 0.0),
    18: (0.0, -8.96232e-05, 0.0),
    19: (0.0, 5.26452e-05, 0.0),
    20: (0.0, 3.84196e-05, 0.0),
    21: (0.0, 6.16533e-05, 0.0),
    22: (0.0, 0.0001473, 0.0),
    23: (0.0, -6.49627e-05, 0.0),
    24: (0.0, -5.07397e-05, 0.0),
    25: (0.0, -0.000585345, 1.30476e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (15.792, 2.15, 1.60999),  # 1
    (23.978, 0.0, 1001.0),
    (23.978208, 0.2, 1.63762),
    (23.78, 2.78, None),
    (14.045, 4.5, 1.497),  # 5
    (-93.714, 0.1, None),
    (12.954, 2.81, 1.497),
    (48.862, 0.93, None),
    (27.146, 2.74, 1.618),
    (-13.584, 0.73, 1.72047),  # 10
    (18.09, 1.34, None),
    (0.0, 0.02, None),
    (13.257, 0.72, 1.90366),
    (5.01, 1.34, 1.618),
    (8.118, 0.75, None),  # 15
    (6.148, 2.11, 1.497),
    (10.525, 2.08, None),
    (-7.323, 3.11, 1.497),
    (-7.585, 0.91, None),
    (14.481, 3.56, 1.58364),  # 20
    (-16.233, 1.9, None),
    (-12.939, 0.71, 1.497),
    (41.071, 4.34, None),
    (-7.245, 0.7, 1.53368),
    (54812.275, 1.21, None),  # 25
    (0.0, 0.38, 1.5164),
    (0.0, 0.29, None),  # 27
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
radius, thickness, index = ROWS[2]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[4]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[9]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[12]
out["f_element8"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[13]
out["f_element9"] = focal_length(build([(radius, thickness, index), (ROWS[14][0], 0.0, None)], first=14))
radius, thickness, index = ROWS[15]
out["f_element10"] = focal_length(build([(radius, thickness, index), (ROWS[16][0], 0.0, None)], first=16))
radius, thickness, index = ROWS[17]
out["f_element11"] = focal_length(build([(radius, thickness, index), (ROWS[18][0], 0.0, None)], first=18))
radius, thickness, index = ROWS[19]
out["f_element12"] = focal_length(build([(radius, thickness, index), (ROWS[20][0], 0.0, None)], first=20))
radius, thickness, index = ROWS[21]
out["f_element13"] = focal_length(build([(radius, thickness, index), (ROWS[22][0], 0.0, None)], first=22))
print(json.dumps(out))

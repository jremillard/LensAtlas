"""Microscope objective for a close object, 12 elements, 15.97 mm, magnification 1.4, NA 0.17. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.8  # no value depends on it
DISTANCE = 31.0672  # of the object

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, 9.37043e-05, 0.0),
    2: (0.0, 8.05222e-05, 0.0),
    5: (0.415, 9.29789e-06, 0.0),
    8: (0.0, 0.000146231, 0.0),
    16: (-0.579, -0.000160507, 0.0),
    17: (0.0, 0.000124501, 0.0),
    18: (0.0, -0.000108756, 0.0),
    19: (0.0, -0.000699654, 0.0),
    20: (0.0, -0.000308028, 0.0),
    21: (0.0, -0.000114935, 0.0),
    22: (0.0, -0.00065385, 0.0),
    23: (0.0, -0.000934773, 6.44915e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (70.275, 2.7, 1.84666),  # 1
    (-30.659, 2.3, None),
    (-17.537, 2.26, 1.65412),
    (35.866, 0.35, None),
    (27.673, 3.95, 1.497),  # 5
    (-17.104, 0.1, None),
    (9.747, 3.94, 1.497),
    (162.593, 0.1, None),
    (24.099, 3.09, 1.618),
    (-26.964, 0.7, 1.72047),  # 10
    (12.683, 0.88, None),
    (0.0, 0.07, None),
    (64.816, 0.7, 1.90366),
    (7.829, 1.84, 1.618),
    (10.768, 0.1, None),  # 15
    (6.611, 3.23, 1.497),
    (-21.476, 1.33, None),
    (-267.827, 0.7, 1.497),
    (6.489, 6.45, None),
    (23.224, 3.31, 1.58364),  # 20
    (-9.742, 3.29, None),
    (-7.668, 0.7, 1.53368),
    (185.012, 13.2, None),
    (0.0, 0.38, 1.5164),
    (0.0, 0.3, None),  # 25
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
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[9]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[12]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[13]
out["f_element8"] = focal_length(build([(radius, thickness, index), (ROWS[14][0], 0.0, None)], first=14))
radius, thickness, index = ROWS[15]
out["f_element9"] = focal_length(build([(radius, thickness, index), (ROWS[16][0], 0.0, None)], first=16))
radius, thickness, index = ROWS[17]
out["f_element10"] = focal_length(build([(radius, thickness, index), (ROWS[18][0], 0.0, None)], first=18))
radius, thickness, index = ROWS[19]
out["f_element11"] = focal_length(build([(radius, thickness, index), (ROWS[20][0], 0.0, None)], first=20))
radius, thickness, index = ROWS[21]
out["f_element12"] = focal_length(build([(radius, thickness, index), (ROWS[22][0], 0.0, None)], first=22))
print(json.dumps(out))

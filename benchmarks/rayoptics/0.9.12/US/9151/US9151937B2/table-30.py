"""Microscope objective for a close object, 11 elements, 5.52 mm, magnification 1.55, NA 0.31. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.28  # no value depends on it
DISTANCE = 16.1781  # of the object

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, 5.96209e-05, 0.0),
    2: (0.0, 4.52358e-05, 0.0),
    3: (3.494, -0.000104703, 0.0),
    6: (0.0, 0.000116629, 0.0),
    14: (-0.579, -1.22009e-05, 0.0),
    15: (0.0, 9.35253e-06, 0.0),
    16: (0.0, -4.21205e-05, 0.0),
    17: (0.0, 3.29945e-05, 0.0),
    18: (0.0, 0.000214586, 0.0),
    19: (0.0, 0.000296805, 0.0),
    20: (0.0, 8.17176e-05, 0.0),
    21: (0.0, -0.000690519, 7.86063e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.93, 3.24, 1.84666),  # 1
    (61.126, 0.64, None),
    (20.022, 2.36, 1.497),
    (64.679, 0.1, None),
    (14.877, 3.79, 1.497),  # 5
    (-20.728, 0.44, None),
    (-22.514, 2.78, 1.618),
    (-8.591, 0.7, 1.72047),
    (-28.84, 0.09, None),
    (0.0, 0.69, None),  # 10
    (-75.968, 0.7, 1.90366),
    (10.025, 3.17, 1.618),
    (-47.134, 7.43, None),
    (11.048, 4.18, 1.497),
    (29.122, 8.18, None),  # 15
    (16.083, 3.74, 1.58364),
    (-23.253, 3.0, None),
    (-11.275, 0.7, 1.497),
    (22.496, 2.4, None),
    (-8.03, 0.7, 1.53368),  # 20
    (19.993, 1.2, None),
    (0.0, 0.3, 1.5164),
    (0.0, 0.31, None),  # 23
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

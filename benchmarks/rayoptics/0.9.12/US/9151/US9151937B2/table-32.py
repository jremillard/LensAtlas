"""Microscope objective for a close object, 11 elements, 10.51 mm, magnification 2, NA 0.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.53  # no value depends on it
DISTANCE = 25.0495  # of the object

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, 6.50944e-05, 0.0),
    2: (0.0, 5.45929e-05, 0.0),
    3: (0.635, -3.35884e-05, 0.0),
    6: (0.0, 0.000178338, 0.0),
    14: (-0.579, -1.6308e-07, 0.0),
    15: (0.0, 7.02281e-08, 0.0),
    16: (0.0, -0.000261423, 0.0),
    17: (0.0, -0.000618829, 0.0),
    18: (0.0, 4.05381e-10, 0.0),
    19: (0.0, -6.67366e-10, 0.0),
    20: (0.0, 3.2197e-10, 0.0),
    21: (0.0, 0.000290162, -7.28026e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (18.031, 1.98, 1.84666),  # 1
    (33.383, 0.3, None),
    (14.122, 2.63, 1.497),
    (112.9, 0.1, None),
    (10.797, 2.81, 1.497),  # 5
    (43.886, 0.22, None),
    (23.68, 2.64, 1.618),
    (-13.093, 0.7, 1.72047),
    (24.412, 0.49, None),
    (0.0, -0.33, None),  # 10
    (21.319, 0.72, 1.90366),
    (5.225, 2.41, 1.618),
    (10.578, 0.1, None),
    (7.0, 3.27, 1.497),
    (8.979, 9.72, None),  # 15
    (11.132, 4.18, 1.58364),
    (-33.189, 2.46, None),
    (-6.616, 0.73, 1.497),
    (19.087, 5.41, None),
    (-10.0, 1.47, 1.53368),  # 20
    (-8.861, 2.27, None),
    (0.0, 0.38, 1.5164),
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

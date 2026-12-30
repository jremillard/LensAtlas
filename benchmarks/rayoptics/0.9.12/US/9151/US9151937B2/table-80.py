"""Microscope objective for a close object, 13 elements, 3.72 mm, magnification 2, NA 0.32. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.19  # no value depends on it
DISTANCE = 2.4924  # of the object

ASPHERES = {  # surface: K, A4, A6
    2: (0.0, 0.000235623, 0.0),
    3: (0.0, -0.000282645, 0.0),
    7: (0.0, -2.81954e-05, 0.0),
    8: (0.0, 0.000597163, 0.0),
    16: (0.0, -0.000321151, 0.0),
    17: (0.0, 4.81608e-05, 0.0),
    18: (0.0, 0.000149059, 0.0),
    19: (0.0, -0.000111086, 0.0),
    20: (0.0, -0.000148114, 0.0),
    25: (0.0, -0.000865591, -1.95796e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-4.006, 2.23, 1.53368),  # 1
    (-5.643, 0.1, None),
    (25.874, 2.62, 1.84666),
    (-8.47, 0.46, None),
    (-9.951, 0.5, 1.58364),  # 5
    (31.833, 0.1, None),
    (15.267, 2.87, 1.497),
    (-7.03, 0.1, None),
    (11.408, 2.73, 1.618),
    (-5.135, 0.7, 1.72047),  # 10
    (5.898, 1.39, None),
    (0.0, 0.95, None),
    (-13.978, 0.7, 1.72047),
    (12.361, 2.62, 1.618),
    (-9.042, 0.05, None),  # 15
    (13.037, 3.38, 1.497),
    (-8.022, 1.85, None),
    (60.912, 0.5, 1.58364),
    (10.361, 4.64, None),
    (7.593, 2.8, 1.6349),  # 20
    (57.244, 3.84, None),
    (-9.323, 0.5, 1.53368),
    (402.242, 1.68, None),
    (-6.0, 0.5, 1.53368),
    (39.607, 0.9, None),  # 25
    (0.0, 0.3, 1.5164),
    (0.0, 0.5, None),  # 27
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
radius, thickness, index = ROWS[23]
out["f_element13"] = focal_length(build([(radius, thickness, index), (ROWS[24][0], 0.0, None)], first=24))
print(json.dumps(out))

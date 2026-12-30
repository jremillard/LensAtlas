"""Microscope objective for a close object, 11 elements, 8.59 mm, magnification 1.05, NA 0.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.43  # no value depends on it
DISTANCE = 21.0275  # of the object

ASPHERES = {  # surface: K, A4
    2: (-3.077, 0.0),
    3: (0.0, -3.60571e-05),
    4: (0.0, -0.000112816),
    5: (-0.996, -7.73645e-05),
    16: (-0.579, 0.000709702),
    17: (0.0, 0.000512138),
    18: (-0.174, -2.01937e-06),
    19: (0.0, -3.03025e-07),
    20: (0.0, 1.53947e-06),
    21: (0.0, -1.55823e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (47.665, 2.51, 1.84666),  # 1
    (-21.643, 0.3, None),
    (-78.703, 0.5, 1.58364),
    (8.889, 0.3, None),
    (8.817, 3.03, 1.497),  # 5
    (-86.12, 0.1, None),
    (9.186, 3.18, 1.497),
    (-23.055, 0.3, None),
    (12.987, 2.57, 1.618),
    (-22.422, 0.87, 1.72047),  # 10
    (5.211, 0.94, None),
    (0.0, 0.3, None),
    (19.357, 1.64, 1.618),
    (-39.123, 0.5, 1.72047),
    (11.556, 3.6, None),  # 15
    (11.244, 2.21, 1.497),
    (5498.309, 2.42, None),
    (8.31, 2.64, 1.6349),
    (32.497, 2.45, None),
    (-8.166, 0.75, 1.53368),  # 20
    (18.771, 2.2, None),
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
print(json.dumps(out))

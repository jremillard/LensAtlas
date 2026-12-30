"""Microscope objective for a close object, 10 elements, 8.63 mm, magnification 1.04, NA 0.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.43  # no value depends on it
DISTANCE = 25.0074  # of the object

ASPHERES = {  # surface: K, A4, A6
    4: (0.0, 0.000196955, 0.0),
    12: (-0.579, 0.000116008, 0.0),
    13: (0.0, 0.000610145, 0.0),
    18: (0.0, 0.000515864, 0.0),
    19: (0.0, -0.000895475, -1.08381e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (20.0, 3.41, 1.497),  # 1
    (-21.403, 0.1, None),
    (10.837, 2.84, 1.497),
    (419.463, 0.1, None),
    (29.618, 2.52, 1.618),  # 5
    (-14.04, 0.7, 1.72047),
    (9.509, 3.36, None),
    (0.0, 0.2, None),
    (15.0, 0.7, 1.59551),
    (4.665, 2.31, 1.64769),  # 10
    (14.569, 0.75, None),
    (18.814, 2.92, 1.497),
    (-8.306, 0.1, None),
    (-27.184, 4.5, 1.864),
    (-13.984, 0.8, None),  # 15
    (-10.364, 2.42, 1.56384),
    (42.568, 2.09, None),
    (-4.588, 0.88, 1.53368),
    (-17.205, 3.7, None),
    (0.0, 0.3, 1.5164),  # 20
    (0.0, 0.31, None),  # 21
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
radius, thickness, index = ROWS[5]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[9]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[11]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
radius, thickness, index = ROWS[13]
out["f_element8"] = focal_length(build([(radius, thickness, index), (ROWS[14][0], 0.0, None)], first=14))
radius, thickness, index = ROWS[15]
out["f_element9"] = focal_length(build([(radius, thickness, index), (ROWS[16][0], 0.0, None)], first=16))
radius, thickness, index = ROWS[17]
out["f_element10"] = focal_length(build([(radius, thickness, index), (ROWS[18][0], 0.0, None)], first=18))
print(json.dumps(out))

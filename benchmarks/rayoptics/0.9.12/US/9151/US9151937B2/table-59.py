"""Microscope objective for a close object, 13 elements, 10.42 mm, magnification 1.33, NA 0.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.52  # no value depends on it
DISTANCE = 29.7989  # of the object

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, 1.81664e-05, 0.0),
    2: (0.0, 3.17867e-05, 0.0),
    5: (-0.472, -1.54652e-05, 0.0),
    8: (0.0, 2.7094e-05, 0.0),
    16: (-0.579, 5.37723e-05, 1.28843e-06),
    19: (0.0, 7.6413e-05, 1.59199e-06),
    20: (0.0, 2.38574e-05, 0.0),
    21: (0.0, -5.41581e-05, 0.0),
    22: (0.0, -9.20996e-05, 0.0),
    23: (0.0, 1.48765e-05, 0.0),
    24: (0.0, 0.000230798, 0.0),
    25: (0.0, -0.000165854, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (22.101, 3.18, 1.84666),  # 1
    (124.65, 0.3, None),
    (114.152, 0.7, 1.62588),
    (16.412, 0.3, None),
    (13.305, 5.99, 1.497),  # 5
    (-31.233, 0.3, None),
    (17.773, 3.61, 1.497),
    (-77.787, 0.3, None),
    (40.293, 3.15, 1.618),
    (-16.251, 0.7, 1.72047),  # 10
    (16.421, 1.03, None),
    (0.0, 0.57, None),
    (-40.907, 0.7, 1.90366),
    (9.293, 3.1, 1.618),
    (-40.883, 1.32, None),  # 15
    (12.708, 2.72, 1.60999),
    (27.809, 0.0, 1001.0),
    (27.809308, 0.2, 1.63762),
    (27.322, 6.28, None),
    (28.448, 1.49, 1.497),  # 20
    (12.258, 7.34, None),
    (10.768, 3.89, 1.58364),
    (-26.41, 3.22, None),
    (-9.722, 0.95, 1.53368),
    (10.802, 3.19, None),  # 25
    (0.0, 0.38, 1.5164),
    (0.0, 0.3, None),  # 27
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
radius, thickness, index = ROWS[17]
out["f_element11"] = focal_length(build([(radius, thickness, index), (ROWS[18][0], 0.0, None)], first=18))
radius, thickness, index = ROWS[19]
out["f_element12"] = focal_length(build([(radius, thickness, index), (ROWS[20][0], 0.0, None)], first=20))
print(json.dumps(out))

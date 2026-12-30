"""Microscope objective for a close object, 11 elements, 7.99 mm, magnification 1.05, NA 0.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.4  # no value depends on it
DISTANCE = 19.9834  # of the object

ASPHERES = {  # surface: K, A4, A6
    2: (-4.214, 0.0, 0.0),
    3: (0.0, 3.91871e-05, 3.19948e-08),
    4: (0.0, -0.000266544, 4.29908e-08),
    5: (-1.434, -0.000194439, 0.0),
    16: (-0.579, 0.000299389, 0.0),
    17: (0.0, -0.000111526, 0.0),
    18: (2.656, -0.00025079, 0.0),
    19: (0.0, 0.000133117, 0.0),
    20: (0.0, 0.000261407, 0.0),
    21: (0.0, -0.000436562, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (96.073, 2.73, 1.84666),  # 1
    (-18.251, 0.3, None),
    (-23.375, 0.5, 1.58364),
    (10.401, 0.3, None),
    (9.515, 3.87, 1.497),  # 5
    (-32.363, 0.1, None),
    (10.328, 3.78, 1.497),
    (-34.714, 0.3, None),
    (10.969, 2.74, 1.618),
    (-26.411, 0.61, 1.72047),  # 10
    (5.686, 1.34, None),
    (0.0, 0.3, None),
    (15.413, 0.5, 1.72047),
    (9.057, 1.61, 1.618),
    (9.689, 1.83, None),  # 15
    (9.565, 2.26, 1.497),
    (340.758, 1.7, None),
    (11.503, 2.38, 1.6349),
    (1563.756, 3.01, None),
    (-5.59, 1.96, 1.53368),  # 20
    (57.014, 2.21, None),
    (0.0, 0.38, 1.5164),
    (0.0, 0.3, None),  # 23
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

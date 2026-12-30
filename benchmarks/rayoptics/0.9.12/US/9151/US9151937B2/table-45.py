"""Microscope objective for a close object, 12 elements, 7.55 mm, magnification 1.33, NA 0.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.38  # no value depends on it
DISTANCE = 15.8312  # of the object

ASPHERES = {  # surface: K, A4
    2: (-2.161, 0.0),
    3: (0.0, 0.000148176),
    4: (0.0, 2.73952e-05),
    5: (10.865, -0.000141264),
    8: (-1.121, 5.97656e-05),
    16: (-0.579, -0.000145146),
    17: (0.0, 5.53442e-05),
    18: (0.704, -1.2322e-05),
    19: (0.0, 4.74431e-06),
    20: (0.0, 1.2915e-06),
    21: (0.0, 1.11008e-06),
    22: (0.0, 2.5906e-06),
    23: (0.0, -1.53883e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (74.956, 2.98, 1.84666),  # 1
    (-14.732, 0.57, None),
    (-12.899, 0.7, 1.58364),
    (43.976, 0.34, None),
    (33.291, 3.01, 1.497),  # 5
    (-17.492, 0.1, None),
    (15.494, 3.16, 1.497),
    (-22.742, 0.3, None),
    (16.979, 2.57, 1.618),
    (-17.66, 0.7, 1.72047),  # 10
    (7.386, 1.26, None),
    (0.0, 0.85, None),
    (-15.256, 0.76, 1.72047),
    (17.797, 1.7, 1.618),
    (48.679, 1.26, None),  # 15
    (14.757, 3.95, 1.497),
    (-9.274, 14.6, None),
    (12.062, 2.8, 1.6349),
    (97.824, 2.82, None),
    (-17.861, 0.7, 1.53368),  # 20
    (237.695, 1.46, None),
    (-11.342, 0.7, 1.53368),
    (17.018, 1.2, None),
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

"""Microscope objective for a close object, 12 elements, 7.45 mm, magnification 1.33, NA 0.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.37  # no value depends on it
DISTANCE = 16.0403  # of the object

ASPHERES = {  # surface: K, A4
    2: (-0.608, 0.0),
    3: (0.0, -9.35581e-05),
    4: (0.0, -0.000170494),
    5: (-1.128, -0.000169703),
    8: (-1.027, 9.58875e-06),
    16: (-0.579, 8.05044e-05),
    17: (0.0, 9.03489e-05),
    18: (-0.016, 3.31417e-06),
    19: (0.0, -2.16071e-06),
    20: (0.0, 2.33119e-06),
    21: (0.0, -5.11799e-06),
    22: (0.0, 2.87005e-06),
    23: (0.0, -7.50459e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-759.356, 2.69, 1.84666),  # 1
    (-16.189, 0.67, None),
    (-15.594, 0.7, 1.58364),
    (13.189, 0.3, None),
    (12.715, 3.6, 1.497),  # 5
    (-30.208, 0.1, None),
    (18.195, 4.42, 1.497),
    (-14.458, 0.3, None),
    (23.874, 1.96, 1.618),
    (58.56, 0.7, 1.72047),  # 10
    (13.172, 5.42, None),
    (0.0, 5.58, None),
    (224.67, 0.7, 1.72047),
    (9.058, 2.04, 1.618),
    (19.643, 0.9, None),  # 15
    (9.888, 3.32, 1.497),
    (-27.891, 2.58, None),
    (9.778, 2.4, 1.6349),
    (18.665, 4.6, None),
    (-8.157, 0.7, 1.53368),  # 20
    (2626.112, 1.31, None),
    (-9.615, 2.09, 1.53368),
    (-515.428, 1.2, None),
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

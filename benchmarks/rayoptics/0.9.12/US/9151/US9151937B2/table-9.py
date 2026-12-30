"""Microscope objective for a close object, 10 elements, 9.35 mm, magnification 1.05, NA 0.21. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.47  # no value depends on it
DISTANCE = 16.9843  # of the object

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, -5.08296e-05, -5.46138e-07),
    4: (0.0, 1.91756e-05, -4.56532e-07),
    6: (0.0, 4.28078e-05, 0.0),
    14: (-0.579, -5.62366e-07, 0.0),
    15: (0.0, 0.00018442, 0.0),
    16: (0.0, -4.3324e-05, 0.0),
    17: (0.0, 0.000144611, 0.0),
    18: (0.0, 0.000283534, 0.0),
    19: (0.0, -0.000746747, 4.74306e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (24.757, 4.5, 1.497),  # 1
    (-20.382, 0.14, None),
    (-83.898, 1.15, 1.53368),
    (28.935, 0.15, None),
    (14.657, 4.68, 1.497),  # 5
    (-22.52, 2.49, None),
    (8.244, 3.9, 1.618),
    (-18.524, 0.7, 1.72047),
    (6.509, 1.16, None),
    (0.0, 1.0, None),  # 10
    (-7.654, 1.06, 1.90366),
    (-19.862, 2.42, 1.618),
    (-14.476, 0.1, None),
    (10.185, 4.1, 1.497),
    (-13.446, 0.1, None),  # 15
    (22.889, 3.01, 1.58364),
    (-29.222, 5.24, None),
    (-6.641, 0.7, 1.53368),
    (16.877, 3.7, None),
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
print(json.dumps(out))

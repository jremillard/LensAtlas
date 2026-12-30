"""Microscope objective for a close object, 13 elements, 9.33 mm, magnification 1.33, NA 0.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.47  # no value depends on it
DISTANCE = 29.7441  # of the object

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, 1.21996e-05, 0.0),
    2: (0.0, 2.73727e-05, 0.0),
    5: (-0.165, -1.1971e-05, 0.0),
    8: (0.0, 3.40041e-05, 0.0),
    16: (-0.579, -1.81901e-05, 2.18274e-07),
    17: (0.0, -9.14712e-05, 5.79438e-07),
    18: (0.0, -0.000204464, 0.0),
    19: (0.0, 3.63528e-05, 0.0),
    24: (0.0, -3.43309e-05, 0.0),
    25: (0.0, -0.000464396, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (23.262, 3.28, 1.84666),  # 1
    (191.812, 1.33, None),
    (53.883, 0.5, 1.62588),
    (14.902, 0.14, None),
    (13.978, 5.96, 1.497),  # 5
    (-29.978, 0.1, None),
    (15.765, 3.37, 1.497),
    (510.224, 0.1, None),
    (32.798, 3.12, 1.618),
    (-19.809, 0.5, 1.72047),  # 10
    (12.325, 1.78, None),
    (0.0, 0.78, None),
    (-140.812, 0.5, 1.90366),
    (9.869, 2.61, 1.618),
    (113.862, 2.42, None),  # 15
    (11.277, 3.74, 1.497),
    (-59.524, 8.1, None),
    (-3485.657, 0.7, 1.497),
    (9.598, 0.46, None),
    (9.139, 5.57, 1.60999),  # 20
    (-16.931, 0.0, 1001.0),
    (-16.931503, 0.2, 1.63762),
    (-49.525, 3.11, None),
    (-7.878, 1.91, 1.53368),
    (24.022, 3.3, None),  # 25
    (0.0, 0.38, 1.5164),
    (0.0, 0.31, None),  # 27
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
print(json.dumps(out))

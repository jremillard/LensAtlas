"""Microscope objective for a close object, 12 elements, 6.94 mm, magnification 1.33, NA 0.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.35  # no value depends on it
DISTANCE = 16.079  # of the object

ASPHERES = {  # surface: K, A4
    2: (-3.154, 0.0),
    3: (0.0, 4.19783e-05),
    4: (0.0, -0.000140144),
    5: (0.014, -0.000186929),
    8: (-4.445, 2.87986e-05),
    16: (-0.579, 8.24143e-06),
    17: (0.0, 2.95157e-05),
    18: (-4.329, 0.000198827),
    19: (0.0, 0.000182474),
    20: (0.0, -5.8506e-05),
    21: (0.0, 7.89211e-12),
    22: (0.0, -0.000193685),
    23: (0.0, -0.000550486),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (31.851, 3.46, 1.84666),  # 1
    (-16.956, 0.92, None),
    (-14.469, 0.79, 1.58364),
    (13.498, 0.11, None),
    (11.902, 3.99, 1.497),  # 5
    (-24.185, 0.1, None),
    (15.502, 3.62, 1.497),
    (-16.536, 0.1, None),
    (17.521, 2.82, 1.618),
    (-12.188, 0.7, 1.72047),  # 10
    (8.905, 1.29, None),
    (0.0, 0.87, None),
    (-25.439, 0.7, 1.72047),
    (7.636, 2.05, 1.618),
    (40.459, 3.76, None),  # 15
    (12.506, 4.08, 1.497),
    (-25.45, 4.84, None),
    (16.621, 2.91, 1.6349),
    (-45.468, 5.15, None),
    (-11.176, 0.7, 1.53368),  # 20
    (28.944, 1.68, None),
    (-16.379, 0.7, 1.53368),
    (19.903, 0.84, None),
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

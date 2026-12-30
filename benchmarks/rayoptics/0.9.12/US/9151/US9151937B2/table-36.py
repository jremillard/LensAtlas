"""Microscope objective for a close object, 11 elements, 8.73 mm, magnification 1.33, NA 0.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.44  # no value depends on it
DISTANCE = 16.1647  # of the object

ASPHERES = {  # surface: K, A4
    2: (-2.632, 0.0),
    3: (0.0, 2.85023e-05),
    4: (0.0, -0.000167992),
    5: (-0.266, -0.000193461),
    8: (-4.885, -9.96312e-06),
    16: (-0.579, 1.15323e-05),
    17: (0.0, 8.61252e-05),
    18: (-1.042, 5.95706e-05),
    19: (0.0, 8.80359e-05),
    20: (0.0, 0.000418334),
    21: (0.0, -0.000224974),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (36.714, 3.44, 1.84666),  # 1
    (-16.452, 0.92, None),
    (-14.367, 0.7, 1.58364),
    (13.393, 0.36, None),
    (12.942, 3.94, 1.497),  # 5
    (-22.078, 0.1, None),
    (13.9, 3.96, 1.497),
    (-17.689, 0.3, None),
    (17.537, 2.78, 1.618),
    (-13.673, 0.7, 1.72047),  # 10
    (9.167, 1.3, None),
    (0.0, 0.93, None),
    (-18.729, 0.7, 1.72047),
    (7.839, 2.04, 1.618),
    (43.718, 4.7, None),  # 15
    (11.769, 4.45, 1.497),
    (-21.669, 4.26, None),
    (14.851, 2.87, 1.6349),
    (-125.046, 5.08, None),
    (-7.502, 0.7, 1.53368),  # 20
    (12.654, 2.99, None),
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

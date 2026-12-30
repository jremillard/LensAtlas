"""Microscope objective for a close object, 11 elements, 11.64 mm, magnification 1.3, NA 0.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.58  # no value depends on it
DISTANCE = 17.1863  # of the object

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, 6.55745e-05, 0.0),
    2: (0.0, 0.000115283, 0.0),
    5: (-0.99, 1.66321e-05, 0.0),
    8: (0.0, 0.000125514, 0.0),
    16: (-0.579, -1.39447e-05, 0.0),
    17: (0.0, 6.26727e-05, 0.0),
    18: (0.0, -5.34476e-05, 0.0),
    19: (0.0, -7.96647e-05, 0.0),
    20: (0.0, 6.62595e-05, 0.0),
    21: (0.0, -6.63922e-05, -4.52844e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (15.101, 3.29, 1.497),  # 1
    (-1411.511, 0.81, None),
    (-675.554, 0.86, 1.5022),
    (13.373, 1.32, None),
    (14.021, 5.03, 1.497),  # 5
    (-18.164, 0.1, None),
    (14.881, 3.21, 1.497),
    (-54.75, 0.32, None),
    (50.0, 3.52, 1.618),
    (-18.151, 1.71, 1.72047),  # 10
    (-3000.0, 0.5, None),
    (0.0, 0.37, None),
    (47.485, 4.43, 1.755),
    (-30.0, 1.93, 1.71775),
    (6.109, 3.62, None),  # 15
    (-7.419, 4.5, 1.497),
    (-8.241, 0.9, None),
    (12.63, 4.46, 1.8061),
    (-59.865, 3.19, None),
    (-14.507, 1.72, 1.60614),  # 20
    (19.347, 1.54, None),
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

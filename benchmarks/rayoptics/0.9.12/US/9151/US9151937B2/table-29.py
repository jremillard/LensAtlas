"""Microscope objective for a close object, 12 elements, 5.41 mm, magnification 1.56, NA 0.31. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.27  # no value depends on it
DISTANCE = 16.0371  # of the object

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, 4.82416e-05, 0.0),
    2: (0.0, 4.12737e-05, 0.0),
    3: (1.92, -6.92724e-05, 0.0),
    6: (0.0, 0.000106996, 0.0),
    14: (-0.579, -5.87534e-05, 0.0),
    15: (0.0, -0.000197727, 0.0),
    16: (0.0, -0.000303525, 0.0),
    17: (0.0, 2.27302e-08, 0.0),
    18: (0.0, 1.91296e-05, 0.0),
    19: (0.0, 0.000102712, 0.0),
    20: (0.0, 9.87048e-11, 0.0),
    21: (0.0, 9.22769e-11, 0.0),
    22: (0.0, 9.06991e-11, 0.0),
    23: (0.0, -0.000867255, 8.57757e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (25.723, 3.03, 1.84666),  # 1
    (149.616, 0.54, None),
    (19.523, 3.74, 1.497),
    (156.58, 0.1, None),
    (20.438, 3.5, 1.497),  # 5
    (-18.183, 0.15, None),
    (-28.405, 3.65, 1.618),
    (-10.074, 0.7, 1.72047),
    (-29.736, 0.03, None),
    (0.0, 0.98, None),  # 10
    (-37.887, 0.7, 1.90366),
    (10.973, 3.19, 1.618),
    (-29.734, 5.2, None),
    (11.85, 4.46, 1.497),
    (32.907, 6.37, None),  # 15
    (-43.174, 0.7, 1.497),
    (-583.895, 1.39, None),
    (16.2, 4.17, 1.58364),
    (-16.507, 2.96, None),
    (-13.189, 0.7, 1.497),  # 20
    (14.167, 2.41, None),
    (-9.282, 0.5, 1.53368),
    (18.028, 1.2, None),
    (0.0, 0.3, 1.5164),
    (0.0, 0.31, None),  # 25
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
radius, thickness, index = ROWS[19]
out["f_element11"] = focal_length(build([(radius, thickness, index), (ROWS[20][0], 0.0, None)], first=20))
radius, thickness, index = ROWS[21]
out["f_element12"] = focal_length(build([(radius, thickness, index), (ROWS[22][0], 0.0, None)], first=22))
print(json.dumps(out))

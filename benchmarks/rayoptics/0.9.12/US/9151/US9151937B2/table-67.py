"""Microscope objective for a close object, 13 elements, 12.29 mm, magnification 3.55, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.61  # no value depends on it
DISTANCE = 2.2682  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.075, -0.000307742, 9.46748e-06, -3.95246e-07, 0.0),
    2: (0.243, -0.000262486, 1.05472e-06, -1.12886e-08, 0.0),
    3: (-0.422, 1.05645e-05, 4.99657e-08, 2.12551e-10, 0.0),
    4: (-2.716, 1.0264e-05, 3.3692e-07, -5.29009e-10, 0.0),
    5: (-1981.989, -2.50643e-06, -1.03156e-08, 0.0, 0.0),
    6: (0.024, 3.45165e-06, -4.51348e-11, 0.0, 0.0),
    7: (-2.412, -1.5125e-05, -7.89064e-08, 6.63287e-10, 0.0),
    8: (1.432, -1.17703e-05, 2.10026e-08, 1.62417e-10, 0.0),
    16: (-1.632, -6.09995e-06, 2.72227e-08, -7.60562e-11, 0.0),
    17: (0.162, -9.42741e-06, -1.49326e-08, 6.00257e-11, 0.0),
    18: (0.151, 1.94021e-06, 1.05693e-07, 8.44621e-10, 0.0),
    19: (-2.829, 3.81519e-06, -6.91852e-08, 2.58538e-10, 0.0),
    20: (-0.623, -2.50444e-06, -3.72162e-08, -1.04792e-09, 0.0),
    21: (-1.166, 2.08328e-05, -9.68055e-08, -1.11067e-10, 0.0),
    22: (-30.999, 2.88686e-05, -9.73152e-08, -4.06882e-10, 1.90801e-13),
    23: (-1.442, -1.86838e-05, -1.59948e-08, -2.14349e-11, -4.13529e-13),
    24: (-4.203, -0.000126702, 3.03286e-07, 8.9865e-10, -3.27718e-12),
    25: (-1.867, -0.000138264, 1.20863e-06, -5.84639e-09, 1.3925e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-11.654, 8.9, 1.53368),  # 1
    (-53.27, 0.09, None),
    (32.497, 7.73, 1.6349),
    (-18.865, 0.05, None),
    (609.908, 0.55, 1.58364),  # 5
    (43.689, 0.05, None),
    (13.655, 8.7, 1.497),
    (-30.942, 0.05, None),
    (54.201, 6.26, 1.618),
    (-13.279, 0.5, 1.72047),  # 10
    (21.817, 2.42, None),
    (0.0, 1.14, None),
    (-31.961, 0.52, 1.72047),
    (25.513, 4.08, 1.618),
    (-33.246, 0.15, None),  # 15
    (18.998, 8.4, 1.497),
    (-27.856, 12.95, None),
    (-14.193, 8.09, 1.58364),
    (-19.094, 4.04, None),
    (-13.249, 10.54, 1.58364),  # 20
    (-10.558, 4.39, None),
    (-22.376, 5.26, 1.6349),
    (-37.463, 0.05, None),
    (10.448, 8.01, 1.53368),
    (5.391, 8.22, None),  # 25
    (0.0, 0.3, 1.5164),
    (0.0, 8.21, None),  # 27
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
radius, thickness, index = ROWS[23]
out["f_element13"] = focal_length(build([(radius, thickness, index), (ROWS[24][0], 0.0, None)], first=24))
print(json.dumps(out))

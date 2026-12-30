"""Microscope objective for a close object, 12 elements, 23.68 mm, magnification 3.56, NA 0.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it
DISTANCE = 1.1539  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-173.796, -0.000335526, 1.26109e-05, -3.73711e-07, 0.0),
    2: (5.924, -1.68456e-05, 1.61406e-08, -3.1389e-11, 0.0),
    3: (-0.972, -6.35538e-07, 1.17469e-09, -2.12993e-13, 0.0),
    4: (-7.795, 6.0895e-07, 2.28598e-09, -1.15413e-12, 0.0),
    5: (-2.835, -1.32987e-06, -7.65103e-10, -7.52953e-14, 0.0),
    6: (6.75, -1.65736e-06, -2.8549e-10, 1.21681e-12, 0.0),
    14: (-0.859, -1.10335e-06, -2.25718e-10, 1.30529e-13, 0.0),
    15: (0.165, 3.95032e-08, -6.71393e-10, 2.80361e-13, 0.0),
    16: (-0.459, 4.57377e-06, -3.03724e-09, 9.29938e-13, 0.0),
    17: (-4.247, 5.69051e-06, -4.82179e-09, 1.67011e-12, 0.0),
    18: (-63.971, 1.34636e-06, -3.87038e-09, -3.48009e-13, 1.77701e-15),
    19: (-1.377, -6.47891e-07, 1.15104e-10, -1.46999e-12, 1.56999e-15),
    20: (-1.324, -3.27595e-06, 5.51173e-09, -9.45068e-13, 5.26132e-15),
    21: (-1.0, 5.09843e-07, -7.59988e-10, -3.15984e-12, 0.0),
    22: (-1.0, -1.12247e-06, -1.43359e-09, -6.54554e-12, 0.0),
    23: (-0.877, -2.88824e-05, 1.68813e-07, -5.77452e-10, 7.15614e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-36.181, 28.58, 1.53368),  # 1
    (-56.946, 0.76, None),
    (61.405, 21.75, 1.6349),
    (-75.609, 1.28, None),
    (31.784, 13.63, 1.497),  # 5
    (-109.442, 0.05, None),
    (-131.758, 11.91, 1.618),
    (-32.872, 1.02, 1.72047),
    (118.946, 2.88, None),
    (0.0, 4.53, None),  # 10
    (-75.872, 1.04, 1.72047),
    (62.232, 13.45, 1.618),
    (-92.209, 2.29, None),
    (55.068, 22.12, 1.497),
    (-67.262, 34.05, None),  # 15
    (-33.41, 0.69, 1.58364),
    (-66.553, 65.37, None),
    (-110.319, 24.35, 1.6349),
    (-70.789, 9.27, None),
    (28.392, 16.92, 1.53368),  # 20
    (-885.222, 0.49, None),
    (189.555, 21.44, 1.53368),
    (11.316, 18.4, None),
    (0.0, 0.3, 1.5164),
    (0.0, 0.07, None),  # 25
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

"""Microscope objective for a close object, 16 elements, 3.98 mm, magnification 3.55, NA 0.62. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.2  # no value depends on it
DISTANCE = 1.3485  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-2.324, -0.000599284, -2.07443e-05, -5.78774e-08),
    2: (-45.725, -0.000342295, -7.55261e-07, -1.43674e-08),
    3: (-4.989, 1.53046e-05, -3.22204e-07, 1.5298e-08),
    4: (10.0, -0.000119884, 7.2004e-07, 1.57561e-08),
    5: (2.681, 5.72765e-06, -6.11721e-07, 7.66294e-09),
    6: (-2.065, 2.37171e-05, 6.14576e-07, 9.37247e-09),
    7: (8.756, -2.94464e-05, -1.23697e-07, 8.83931e-09),
    8: (-18.39, 1.93047e-05, 8.03884e-07, -2.96453e-09),
    9: (4.712, 2.70731e-07, 5.42517e-07, -1.96572e-10),
    10: (0.59, 9.35359e-05, 8.42783e-08, 1.487e-09),
    11: (1.834, 2.94251e-05, -5.71155e-08, 8.02874e-09),
    12: (-8.347, -9.71672e-05, 9.03846e-09, 5.98733e-09),
    17: (-0.493, -1.13272e-05, -1.7752e-07, 1.69868e-09),
    18: (0.0, 4.90449e-05, 8.80405e-08, 2.05302e-12),
    23: (-0.34, -4.99251e-06, -1.15596e-07, 5.65807e-10),
    24: (0.0, -2.71164e-05, -5.85984e-08, 5.28978e-10),
    25: (-1.287, -5.62805e-05, -7.66209e-08, -1.46489e-09),
    26: (-28.138, -8.59208e-06, -1.62519e-07, -5.25099e-10),
    27: (-11.343, -9.45284e-05, 8.98312e-07, -3.28383e-09),
    28: (-1.166, -0.000225428, 2.61901e-06, -9.6565e-09),
    29: (-0.771, -0.000176889, 3.16654e-06, -5.43037e-08),
    30: (0.0, -0.000396799, 8.5297e-07, -2.37397e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-51.987, 5.12, 1.85135),  # 1
    (34.312, 0.5, None),
    (36.711, 2.87, 1.53366),
    (-92.469, 0.2, None),
    (26.612, 4.74, 1.497),  # 5
    (-11.451, 0.05, None),
    (45.611, 2.06, 1.497),
    (-54.045, 0.2, None),
    (33.57, 3.44, 1.63484),
    (-21.835, 1.05, None),  # 10
    (-19.881, 0.5, 1.5836),
    (20.272, 0.52, None),
    (29.888, 5.28, 1.497),
    (-9.919, 0.5, 1.72047),
    (2653.84, 0.67, None),  # 15
    (0.0, 0.0, None),
    (22.326, 5.73, 1.53366),
    (-48.583, 0.5, None),
    (-361.891, 3.71, 1.497),
    (-14.58, 0.81, 1.72047),  # 20
    (49.171, 13.96, 1.497),
    (-23.109, 1.04, None),
    (34.641, 3.26, 1.84666),
    (68.766, 8.81, None),
    (14.872, 7.26, 1.53366),  # 25
    (-32.487, 0.2, None),
    (24.86, 4.91, 1.53366),
    (5.064, 10.91, None),
    (-6.358, 3.04, 1.53366),
    (-143.898, 1.0, None),  # 30
    (0.0, 0.3, 1.51633),
    (0.0, 2.0, None),  # 32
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
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[12]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[13]
out["f_element8"] = focal_length(build([(radius, thickness, index), (ROWS[14][0], 0.0, None)], first=14))
radius, thickness, index = ROWS[16]
out["f_element9"] = focal_length(build([(radius, thickness, index), (ROWS[17][0], 0.0, None)], first=17))
radius, thickness, index = ROWS[18]
out["f_element10"] = focal_length(build([(radius, thickness, index), (ROWS[19][0], 0.0, None)], first=19))
radius, thickness, index = ROWS[19]
out["f_element11"] = focal_length(build([(radius, thickness, index), (ROWS[20][0], 0.0, None)], first=20))
radius, thickness, index = ROWS[20]
out["f_element12"] = focal_length(build([(radius, thickness, index), (ROWS[21][0], 0.0, None)], first=21))
radius, thickness, index = ROWS[22]
out["f_element13"] = focal_length(build([(radius, thickness, index), (ROWS[23][0], 0.0, None)], first=23))
radius, thickness, index = ROWS[24]
out["f_element14"] = focal_length(build([(radius, thickness, index), (ROWS[25][0], 0.0, None)], first=25))
radius, thickness, index = ROWS[26]
out["f_element15"] = focal_length(build([(radius, thickness, index), (ROWS[27][0], 0.0, None)], first=27))
radius, thickness, index = ROWS[28]
out["f_element16"] = focal_length(build([(radius, thickness, index), (ROWS[29][0], 0.0, None)], first=29))
print(json.dumps(out))

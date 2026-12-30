"""Microscope objective for a close object, 12 elements, 2.62 mm, magnification 8.37, NA 0.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.13  # no value depends on it
DISTANCE = 0.2064  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-88.989, -0.00599357, 0.00673377, -0.00461378, 0.0),
    2: (5.622, -0.00989655, 0.000820507, -0.000150643, 0.0),
    3: (-1.54, -0.000459246, 0.000109257, -3.18105e-06, 0.0),
    4: (-25.93, 0.000683244, 0.000111972, -2.05324e-06, 0.0),
    5: (-3.141, -0.000344558, -5.70704e-06, -5.53375e-08, 0.0),
    6: (7.221, -0.000936274, -1.66819e-05, 2.04119e-06, 0.0),
    14: (-1.09, -0.000788092, -1.01703e-05, 3.83265e-07, 0.0),
    15: (-24.035, 8.25593e-05, 1.5339e-06, -6.89536e-09, 0.0),
    16: (-3.821, -3.09218e-05, 1.81194e-07, 1.48021e-07, 0.0),
    17: (-0.514, 0.000171442, -2.85613e-05, 5.77601e-07, 0.0),
    18: (-0.768, 0.00397431, -0.000153083, 1.20068e-06, 0.0),
    19: (0.112, 0.00302336, -0.000124246, 1.29603e-06, 0.0),
    20: (-105.496, 0.000778025, -0.000200034, 6.78493e-06, -2.0901e-07),
    21: (-0.635, -0.000486148, -4.19913e-07, -1.09125e-06, 1.63697e-08),
    22: (-1.372, -0.00425916, 3.29135e-05, 1.23251e-05, -3.4489e-07),
    23: (-0.921, -0.0247609, 0.00180785, -2.77502e-05, -3.48041e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-5.138, 2.14, 1.53368),  # 1
    (-6.198, 0.05, None),
    (8.105, 2.22, 1.6349),
    (-11.185, 0.05, None),
    (3.574, 3.37, 1.497),  # 5
    (-13.843, 0.05, None),
    (-14.787, 2.55, 1.618),
    (-4.61, 0.53, 1.72047),
    (125.202, 0.12, None),
    (0.0, 0.37, None),  # 10
    (-29.837, 0.53, 1.72047),
    (7.231, 2.99, 1.618),
    (-33.219, 0.05, None),
    (7.572, 2.49, 1.497),
    (-27.697, 0.1, None),  # 15
    (33.001, 3.56, 1.497),
    (-10.371, 2.8, None),
    (-4.952, 1.36, 1.58364),
    (-14.665, 3.75, None),
    (-17.212, 2.97, 1.6349),  # 20
    (-7.864, 0.96, None),
    (3.95, 4.37, 1.53368),
    (1.555, 3.21, None),
    (0.0, 0.3, 1.5164),
    (0.0, 11.94, None),  # 25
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

"""Microscope objective for a close object, 11 elements, 5.65 mm, magnification 1.99, NA 0.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.28  # no value depends on it
DISTANCE = 3.6992  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-3.628, 0.002212, -0.000231748, 5.92955e-05, 0.0),
    2: (-4.147, 0.000198768, -0.000164515, 1.62766e-05, 0.0),
    3: (-0.23, 0.000123394, 5.43421e-06, 4.73002e-06, 0.0),
    4: (-128.688, 2.32019e-05, 4.04905e-05, 8.00733e-06, 0.0),
    5: (-2.606, -0.000331913, 5.077e-06, -4.3705e-06, 0.0),
    6: (6.614, -0.000177928, -3.96916e-05, -5.59983e-07, 0.0),
    14: (-0.665, -0.000637173, 3.43918e-06, -3.68651e-07, 0.0),
    15: (-0.288, 6.95438e-05, -1.77347e-05, 4.94606e-07, 0.0),
    16: (-0.71, 0.00467166, -0.000363236, 1.79484e-05, 0.0),
    17: (-0.162, 0.00432027, -4.81582e-05, 5.13546e-06, 0.0),
    18: (-0.001, -0.000262657, -0.000272183, 8.71964e-06, 1.73439e-07),
    19: (0.002, -0.000381707, -1.4247e-05, -2.09683e-06, 8.8363e-08),
    20: (-2.233, -0.00178749, 0.00013814, 1.79702e-05, -6.32913e-07),
    21: (-0.253, -0.0147421, 0.00026626, -2.46439e-06, 3.18446e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-2.994, 0.88, 1.53368),  # 1
    (-8.073, 0.05, None),
    (6.018, 1.86, 1.6349),
    (-20.49, 0.05, None),
    (3.224, 2.35, 1.497),  # 5
    (-12.832, 0.05, None),
    (-29.415, 1.62, 1.618),
    (-3.584, 0.5, 1.72047),
    (8.995, 0.5, None),
    (0.0, 0.63, None),  # 10
    (-4.307, 0.5, 1.72047),
    (7.428, 2.35, 1.618),
    (-4.986, 0.05, None),
    (4.49, 3.26, 1.497),
    (-11.421, 3.45, None),  # 15
    (-3.264, 0.5, 1.58364),
    (16.176, 2.44, None),
    (30.183, 2.05, 1.6349),
    (-5.566, 0.05, None),
    (4.781, 3.1, 1.53368),  # 20
    (2.375, 2.0, None),
    (0.0, 0.3, 1.5164),
    (0.0, 0.8, None),  # 23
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
print(json.dumps(out))

"""Microscope objective for a close object, 12 elements, 7.55 mm, magnification 1.33, NA 0.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.38  # no value depends on it
DISTANCE = 15.8408  # of the object

ASPHERES = {  # surface: K, A4
    2: (-2.471, 0.0),
    3: (0.0, 0.000172263),
    4: (0.0, 3.64682e-05),
    5: (13.812, -0.00016567),
    8: (-1.177, 8.11125e-05),
    16: (-0.579, -0.000127084),
    17: (0.0, 4.62229e-05),
    18: (0.914, -7.54532e-06),
    19: (0.0, 1.97223e-06),
    20: (0.0, 4.00526e-07),
    21: (0.0, 8.92606e-07),
    22: (0.0, 5.45128e-07),
    23: (0.0, -3.69544e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (71.023, 2.8, 1.84666),  # 1
    (-14.922, 0.95, None),
    (-12.661, 0.7, 1.58364),
    (52.837, 0.32, None),
    (34.772, 2.72, 1.497),  # 5
    (-16.453, 0.1, None),
    (17.24, 2.71, 1.497),
    (-21.457, 0.3, None),
    (17.407, 2.53, 1.618),
    (-17.609, 0.7, 1.72047),  # 10
    (7.015, 1.23, None),
    (0.0, 0.75, None),
    (-16.751, 0.77, 1.72047),
    (18.568, 1.71, 1.618),
    (54.564, 1.28, None),  # 15
    (16.776, 3.75, 1.497),
    (-8.639, 15.6, None),
    (12.605, 2.73, 1.6349),
    (175.251, 2.76, None),
    (-17.864, 0.7, 1.53368),  # 20
    (246.294, 1.46, None),
    (-11.062, 0.7, 1.53368),
    (16.891, 1.2, None),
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

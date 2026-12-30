"""Microscope objective for a close object, 13 elements, 4.06 mm, magnification 2.55, NA 0.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.2  # no value depends on it
DISTANCE = 11.4952  # of the object

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, -8.60855e-06, 0.0),
    2: (0.0, 5.67857e-05, 0.0),
    5: (-0.732, 8.88649e-05, 0.0),
    8: (0.0, 9.71863e-05, 0.0),
    16: (-0.579, 3.62332e-05, 0.0),
    17: (0.0, -4.68359e-05, 0.0),
    18: (0.0, -0.000390596, 0.0),
    19: (0.0, 5.65832e-09, 0.0),
    20: (0.0, 0.000129627, 0.0),
    21: (0.0, 0.000261604, 0.0),
    22: (0.0, 6.73337e-11, 0.0),
    23: (0.0, -2.85935e-10, 0.0),
    24: (0.0, -1.78374e-11, 0.0),
    25: (0.0, -0.00117807, -1.38777e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (32.463, 2.9, 1.84666),  # 1
    (-21.826, 0.1, None),
    (-115.439, 0.7, 1.65412),
    (19.615, 0.71, None),
    (22.162, 3.86, 1.497),  # 5
    (-24.111, 0.1, None),
    (34.797, 3.13, 1.497),
    (-16.663, 0.1, None),
    (-45.805, 3.04, 1.618),
    (-9.473, 0.7, 1.72047),  # 10
    (97.538, 0.68, None),
    (0.0, 0.42, None),
    (213.328, 0.7, 1.90366),
    (9.662, 3.29, 1.618),
    (-95.685, 0.1, None),  # 15
    (11.359, 4.5, 1.497),
    (192.634, 12.2, None),
    (-46.287, 0.7, 1.497),
    (55.888, 3.89, None),
    (15.242, 3.43, 1.58364),  # 20
    (-12.872, 3.53, None),
    (-9.883, 0.7, 1.497),
    (10.33, 2.47, None),
    (-8.858, 0.47, 1.53368),
    (38.821, 2.5, None),  # 25
    (0.0, 0.3, 1.5164),
    (0.0, 0.3, None),  # 27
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

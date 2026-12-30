"""Microscope objective for a close object, 12 elements, 8.33 mm, magnification 1.6, NA 0.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.42  # no value depends on it
DISTANCE = 23.7127  # of the object

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, 1.89575e-05, 0.0),
    2: (0.0, 2.05342e-05, 0.0),
    3: (-1.001, -2.79051e-05, 0.0),
    16: (-0.579, -9.97074e-05, 0.0),
    17: (0.0, 4.56155e-05, 0.0),
    18: (0.0, -0.000155616, 0.0),
    19: (0.0, -9.53455e-05, 0.0),
    20: (0.0, 6.03104e-05, 0.0),
    21: (0.0, 5.76196e-05, 0.0),
    22: (0.0, 5.52326e-05, 0.0),
    23: (0.0, -0.000167453, -3.57134e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (14.849, 2.81, 1.84666),  # 1
    (24.251, 1.16, None),
    (11.029, 2.65, 1.497),
    (-159.692, 0.1, None),
    (24.766, 1.11, 1.60999),  # 5
    (25.004, 0.0, 1001.0),
    (25.004394, 0.2, 1.63762),
    (24.343, 0.11, None),
    (16.634, 2.86, 1.618),
    (-14.55, 0.72, 1.72047),  # 10
    (28.345, 0.47, None),
    (0.0, -0.05, None),
    (28.631, 0.72, 1.90366),
    (6.286, 1.64, 1.618),
    (14.078, 5.35, None),  # 15
    (7.582, 3.02, 1.497),
    (14.928, 8.0, None),
    (15.671, 3.78, 1.58364),
    (-20.144, 1.79, None),
    (-10.482, 0.7, 1.497),  # 20
    (8.846, 3.5, None),
    (13.317, 2.28, 1.53368),
    (9.855, 2.7, None),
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
radius, thickness, index = ROWS[6]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[9]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[12]
out["f_element8"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[13]
out["f_element9"] = focal_length(build([(radius, thickness, index), (ROWS[14][0], 0.0, None)], first=14))
radius, thickness, index = ROWS[15]
out["f_element10"] = focal_length(build([(radius, thickness, index), (ROWS[16][0], 0.0, None)], first=16))
radius, thickness, index = ROWS[17]
out["f_element11"] = focal_length(build([(radius, thickness, index), (ROWS[18][0], 0.0, None)], first=18))
radius, thickness, index = ROWS[19]
out["f_element12"] = focal_length(build([(radius, thickness, index), (ROWS[20][0], 0.0, None)], first=20))
print(json.dumps(out))

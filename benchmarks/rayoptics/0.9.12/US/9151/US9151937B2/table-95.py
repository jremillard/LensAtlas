"""Microscope objective for a close object, 13 elements, 3.75 mm, magnification 2, NA 0.32. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.19  # no value depends on it
DISTANCE = 2.0239  # of the object

ASPHERES = {  # surface: K, A4, A6
    2: (0.0, 4.4501e-05, 0.0),
    3: (0.0, 8.14332e-05, 0.0),
    16: (0.0, -0.000269612, 0.0),
    17: (0.0, 9.67105e-05, 0.0),
    18: (0.0, -2.8128e-05, 0.0),
    19: (0.0, 4.63309e-05, 0.0),
    20: (0.0, -7.88627e-05, 0.0),
    25: (0.0, -0.00152626, -3.11735e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-7.0, 2.11, 1.53368),  # 1
    (-5.323, 0.1, None),
    (22.215, 2.37, 1.84666),
    (-9.11, 2.81, None),
    (-5.145, 0.5, 1.60999),  # 5
    (-11.263, 0.0, 1001.0),
    (-11.262641, 0.2, 1.63762),
    (91.067, 0.65, None),
    (83.446, 2.36, 1.618),
    (-4.282, 0.7, 1.72047),  # 10
    (-10.57, 0.1, None),
    (0.0, 1.06, None),
    (-11.698, 0.7, 1.72047),
    (10.934, 2.92, 1.618),
    (-10.364, 0.05, None),  # 15
    (10.909, 3.56, 1.497),
    (-11.347, 2.54, None),
    (10.087, 1.66, 1.58364),
    (7.386, 4.73, None),
    (13.468, 2.76, 1.6349),  # 20
    (-20.719, 2.7, None),
    (127.874, 0.5, 1.53368),
    (4.905, 2.69, None),
    (-6.683, 0.5, 1.53368),
    (42.216, 1.1, None),  # 25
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
radius, thickness, index = ROWS[21]
out["f_element13"] = focal_length(build([(radius, thickness, index), (ROWS[22][0], 0.0, None)], first=22))
print(json.dumps(out))

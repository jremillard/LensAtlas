"""Microscope objective for a close object, 12 elements, 14.81 mm, magnification 1.4, NA 0.17. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.74  # no value depends on it
DISTANCE = 31.5956  # of the object

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, 5.94361e-05, 0.0),
    2: (0.0, 5.27712e-05, 0.0),
    5: (-0.816, -7.30838e-06, 0.0),
    8: (0.0, 0.000101191, 0.0),
    16: (-0.579, -6.69835e-05, 0.0),
    17: (0.0, -5.31017e-05, 0.0),
    18: (0.0, -0.000511715, 0.0),
    19: (0.0, -0.000464797, 0.0),
    20: (0.0, -0.00029252, 0.0),
    21: (0.0, 0.000124424, 0.0),
    22: (0.0, 9.16605e-05, 0.0),
    23: (0.0, -0.000517129, -2.60414e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (52.649, 2.73, 1.84666),  # 1
    (-38.622, 2.79, None),
    (-19.976, 2.81, 1.65412),
    (30.338, 0.2, None),
    (20.044, 4.31, 1.497),  # 5
    (-18.337, 0.1, None),
    (10.677, 4.3, 1.497),
    (161.939, 0.12, None),
    (24.169, 3.23, 1.618),
    (-32.541, 0.71, 1.72047),  # 10
    (12.119, 0.91, None),
    (0.0, 0.15, None),
    (49.063, 0.77, 1.90366),
    (7.771, 1.92, 1.618),
    (10.588, 0.2, None),  # 15
    (6.409, 4.13, 1.497),
    (-23.504, 1.62, None),
    (-223.234, 0.71, 1.497),
    (6.065, 7.57, None),
    (20.127, 3.49, 1.58364),  # 20
    (-9.164, 2.84, None),
    (-13.178, 0.79, 1.53368),
    (11.671, 9.7, None),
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

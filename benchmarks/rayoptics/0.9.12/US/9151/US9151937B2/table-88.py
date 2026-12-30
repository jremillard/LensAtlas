"""Microscope objective for a close object, 11 elements, 1.99 mm, magnification 4.18, NA 0.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.1  # no value depends on it
DISTANCE = 0.6495  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-2.227, 0.00103707, -0.00366686, 0.0028738, 0.0),
    2: (3.573, -0.0172203, 0.00219859, -0.000334713, 0.0),
    3: (0.001, 0.000691776, 2.83494e-05, 8.43494e-09, 0.0),
    4: (-16.058, 0.000558712, 0.000120511, -1.10589e-06, 0.0),
    5: (-3.338, -0.000915433, 1.68698e-05, -5.04647e-06, 0.0),
    6: (10.493, -0.000485932, -8.48143e-07, 2.8774e-06, 0.0),
    14: (-0.972, -0.000954935, -1.60895e-05, 9.62636e-07, 0.0),
    15: (0.853, 7.88421e-05, -7.27968e-05, 1.26076e-06, 0.0),
    16: (-0.842, 0.00487822, -0.000371445, -1.52508e-05, 0.0),
    17: (-1.191, 0.00367852, -5.93789e-05, -5.04387e-06, 0.0),
    18: (-144.172, 0.00113639, -0.000417245, 1.97474e-05, -9.49865e-07),
    19: (0.008, -0.000804993, 1.17608e-05, -2.70155e-06, -3.55017e-08),
    20: (-2.462, -0.00602434, -6.10236e-07, 4.06972e-05, -1.3105e-06),
    21: (-0.99, -0.0354488, 0.00428101, -0.000294472, 1.55285e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-2.732, 1.36, 1.53368),  # 1
    (-4.589, 0.05, None),
    (7.247, 1.87, 1.6349),
    (-8.455, 0.05, None),
    (3.138, 2.15, 1.497),  # 5
    (-12.154, 0.04, None),
    (-15.11, 1.79, 1.618),
    (-3.447, 0.5, 1.72047),
    (25.308, 0.17, None),
    (0.0, -0.01, None),  # 10
    (110.943, 0.5, 1.72047),
    (4.107, 2.6, 1.618),
    (-9.964, 0.05, None),
    (5.28, 2.65, 1.497),
    (-11.739, 3.54, None),  # 15
    (-3.025, 2.06, 1.58364),
    (-7.825, 1.5, None),
    (-15.729, 2.16, 1.6349),
    (-5.597, 0.34, None),
    (3.756, 3.64, 1.53368),  # 20
    (1.383, 2.0, None),
    (0.0, 0.3, 1.5164),
    (0.0, 1.54, None),  # 23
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

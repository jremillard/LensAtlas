"""Microscope objective for a close object, 12 elements, 14.41 mm, magnification 1.33, NA 0.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.72  # no value depends on it
DISTANCE = 30.8805  # of the object

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, 5.83731e-05, 0.0),
    2: (0.0, 5.27684e-05, 0.0),
    5: (-0.912, -8.58617e-06, 0.0),
    8: (0.0, 0.000102848, 0.0),
    16: (-0.579, -3.17468e-05, 0.0),
    17: (0.0, -0.000140882, 0.0),
    18: (0.0, -0.000746576, 0.0),
    19: (0.0, -0.000642486, 0.0),
    20: (0.0, -0.000269039, 0.0),
    21: (0.0, 0.000154596, 0.0),
    22: (0.0, 0.00012542, 0.0),
    23: (0.0, -0.000564464, -5.63513e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (48.29, 4.0, 1.84666),  # 1
    (-46.881, 2.58, None),
    (-22.804, 1.76, 1.65412),
    (27.062, 0.14, None),
    (18.619, 5.28, 1.497),  # 5
    (-19.533, 0.1, None),
    (10.604, 4.45, 1.497),
    (131.823, 0.1, None),
    (23.442, 3.28, 1.618),
    (-31.03, 0.7, 1.72047),  # 10
    (11.383, 1.2, None),
    (0.0, -0.09, None),
    (36.337, 0.7, 1.90366),
    (7.635, 2.06, 1.618),
    (10.913, 0.1, None),  # 15
    (6.511, 4.5, 1.497),
    (-24.12, 1.67, None),
    (-46.412, 0.73, 1.497),
    (6.211, 4.33, None),
    (16.578, 3.8, 1.58364),  # 20
    (-8.549, 2.73, None),
    (-9.091, 0.7, 1.53368),
    (18.805, 10.2, None),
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

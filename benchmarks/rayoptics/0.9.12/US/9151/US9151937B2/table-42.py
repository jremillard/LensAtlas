"""Microscope objective for a close object, 14 elements, 5.31 mm, magnification 1.32, NA 0.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.27  # no value depends on it
DISTANCE = 11.1006  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, -0.000220622, 1.84877e-06, 0.0),
    5: (0.0, -0.000239829, 1.41106e-06, 0.0),
    6: (-1.082, -0.000294477, 2.1588e-06, 0.0),
    7: (-0.17, 9.0464e-05, 1.7438e-06, 0.0),
    19: (0.0, -0.000193247, -2.53963e-06, -5.808e-08),
    20: (0.0, 0.000392431, -6.94103e-06, 2.82007e-08),
    25: (0.0, 0.000884524, -1.13249e-05, 3.91153e-07),
    26: (0.0, -0.00062136, 1.53368e-05, -3.89452e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (40.476, 1.93, 1.84666),  # 1
    (-18.855, 1.0, 1.788),
    (-25.769, 5.63, None),
    (-12.272, 1.63, 1.58366),
    (12.511, 0.1, None),  # 5
    (8.053, 3.59, 1.497),
    (-9.092, 0.1, None),
    (36.029, 2.41, 1.618),
    (-8.0, 1.85, 1.72047),
    (127.453, 0.79, None),  # 10
    (0.0, 0.3, None),
    (11.461, 0.6, 1.90366),
    (5.817, 1.6, 1.53996),
    (12.21, 0.1, None),
    (8.567, 1.27, 1.48749),  # 15
    (13.023, 0.57, None),
    (12.975, 1.75, 1.497),
    (21.711, 0.1, None),
    (13.032, 3.0, 1.63491),
    (-10.432, 0.1, None),  # 20
    (32.856, 1.8, 1.497),
    (5.469, 3.3, None),
    (-8.726, 3.0, 1.84666),
    (-9.698, 4.14, None),
    (-7.32, 0.6, 1.63491),  # 25
    (17.259, 1.08, None),
    (0.0, 0.38, 1.51641),
    (0.0, 0.3, None),  # 28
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
radius, thickness, index = ROWS[1]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[3]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[8]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[11]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
radius, thickness, index = ROWS[12]
out["f_element8"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[14]
out["f_element9"] = focal_length(build([(radius, thickness, index), (ROWS[15][0], 0.0, None)], first=15))
radius, thickness, index = ROWS[16]
out["f_element10"] = focal_length(build([(radius, thickness, index), (ROWS[17][0], 0.0, None)], first=17))
radius, thickness, index = ROWS[18]
out["f_element11"] = focal_length(build([(radius, thickness, index), (ROWS[19][0], 0.0, None)], first=19))
radius, thickness, index = ROWS[20]
out["f_element12"] = focal_length(build([(radius, thickness, index), (ROWS[21][0], 0.0, None)], first=21))
radius, thickness, index = ROWS[22]
out["f_element13"] = focal_length(build([(radius, thickness, index), (ROWS[23][0], 0.0, None)], first=23))
radius, thickness, index = ROWS[24]
out["f_element14"] = focal_length(build([(radius, thickness, index), (ROWS[25][0], 0.0, None)], first=25))
print(json.dumps(out))

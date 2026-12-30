"""Microscope objective for a close object, 13 elements, 5.34 mm, magnification 1.32, NA 0.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.27  # no value depends on it
DISTANCE = 11.4942  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, -0.000176429, 6.30527e-07, 0.0),
    5: (0.0, -0.000232457, -6.86686e-07, 0.0),
    6: (-1.081, -0.000289278, 1.34631e-06, 0.0),
    7: (-0.3, 4.59425e-05, 1.4999e-06, 0.0),
    17: (0.0, -0.000267915, -3.04912e-06, -1.25579e-07),
    18: (0.0, 0.000385802, -8.6976e-06, -2.98874e-08),
    23: (0.0, 0.000884524, -1.13249e-05, 3.91153e-07),
    24: (0.0, -0.00062136, 1.53368e-05, -3.89452e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (25.769, 1.0, 1.788),  # 1
    (18.855, 2.85, 1.84666),
    (-40.476, 5.37, None),
    (-12.747, 0.6, 1.58366),
    (11.476, 0.1, None),  # 5
    (8.066, 3.75, 1.497),
    (-8.996, 0.1, None),
    (24.048, 2.6, 1.618),
    (-8.0, 1.0, 1.72047),
    (26.872, 1.85, None),  # 10
    (0.0, 0.3, None),
    (9.076, 0.6, 1.90366),
    (5.849, 1.82, 1.53996),
    (16.303, 1.19, None),
    (10.078, 2.13, 1.497),  # 15
    (27.029, 0.1, None),
    (14.378, 3.0, 1.63491),
    (-11.061, 0.1, None),
    (30.935, 1.06, 1.497),
    (5.275, 2.65, None),  # 20
    (-8.961, 3.0, 1.75299),
    (-10.149, 5.48, None),
    (-7.32, 0.6, 1.63491),
    (17.259, 1.08, None),
    (0.0, 0.38, 1.51641),  # 25
    (0.0, 0.29, None),  # 26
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
print(json.dumps(out))

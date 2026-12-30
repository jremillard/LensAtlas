"""Reproduction lens for a close object, 14 elements, 44.83 mm, magnification 0.43, NA 0.09. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it
DISTANCE = 60.0449  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-1.0, 2.5778e-06, -3.39251e-09, 0.0),
    6: (-5.402, 1.40958e-05, -5.92552e-09, 0.0),
    13: (0.0, -5.14399e-06, 7.6832e-09, 0.0),
    14: (0.357, 1.27446e-05, 8.18251e-09, 0.0),
    18: (-1.248, 3.36805e-06, 3.20443e-09, 0.0),
    19: (-7.306, -5.2366e-06, 1.75914e-08, 0.0),
    24: (-1.685, -4.14372e-05, 0.0, 0.0),
    25: (0.0, -2.49691e-05, 0.0, 0.0),
    26: (0.345, 5.54883e-07, 2.92551e-09, 0.0),
    27: (0.0, -2.24294e-05, 6.07817e-09, -3.27821e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (290.23, 16.85, 1.91082),  # 1
    (-286.471, 1.5, None),
    (-4871.735, 9.9, 1.91082),
    (-219.148, 41.06, None),
    (-41.687, 1.5, 1.5836),  # 5
    (46.368, 8.17, None),
    (44.4, 9.66, 1.497),
    (-55.892, 15.38, None),
    (-323.128, 4.44, 1.84666),
    (-32.362, 1.5, 1.72047),  # 10
    (53.552, 1.68, None),
    (0.0, -1.32, None),
    (30.518, 6.58, 1.53366),
    (-27.831, 0.18, None),
    (-33.267, 1.5, 1.72047),  # 15
    (46.956, 5.22, 1.618),
    (-83.952, 4.32, None),
    (47.816, 6.84, 1.497),
    (-87.06, 0.62, None),
    (27.83, 5.99, 1.72),  # 20
    (70.475, 1.26, None),
    (78.102, 1.67, 1.58313),
    (18.075, 11.55, None),
    (-49.38, 4.5, 1.53366),
    (-32.783, 10.93, None),  # 25
    (-26.91, 5.0, 1.53366),
    (104.671, 2.5, None),
    (0.0, 0.3, 1.51633),
    (0.0, 0.7, None),  # 29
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
radius, thickness, index = ROWS[23]
out["f_element13"] = focal_length(build([(radius, thickness, index), (ROWS[24][0], 0.0, None)], first=24))
radius, thickness, index = ROWS[25]
out["f_element14"] = focal_length(build([(radius, thickness, index), (ROWS[26][0], 0.0, None)], first=26))
print(json.dumps(out))

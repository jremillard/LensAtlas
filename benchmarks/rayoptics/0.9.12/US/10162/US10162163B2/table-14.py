"""Reproduction lens for a close object, 12 elements, 49.78 mm, magnification 0.09, NA 0.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 31.0108  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, 0.000402938, 0.0, 0.0),
    8: (0.0, 0.000437562, 0.0, 0.0),
    12: (0.0, 0.000209449, -6.92868e-06, 0.0),
    13: (1.107, 0.000151973, -1.58258e-06, 0.0),
    17: (0.0, -0.000172712, -1.05905e-06, 0.0),
    18: (0.0, -0.000149408, 3.17757e-07, 0.0),
    21: (0.0, -0.000141009, 0.0, 0.0),
    22: (0.0, 2.6422e-05, 2.10643e-06, 0.0),
    23: (0.0, 2.35045e-05, 2.12734e-06, 0.0),
    24: (0.0, 5.61865e-05, -1.25386e-06, 2.32822e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 15.35, 1.91082),  # 1
    (-177.355, 0.5, None),
    (60.0, 20.0, 1.91082),
    (81.611, 47.01, None),
    (42.059, 4.5, 1.70154),  # 5
    (7.944, 5.86, None),
    (-12.458, 4.5, 1.53366),
    (-11.677, 4.41, None),
    (81.074, 4.44, 1.72047),
    (30.0, 1.15, None),  # 10
    (0.0, 0.97, None),
    (-69.825, 2.38, 1.53366),
    (-11.548, 0.4, None),
    (-21.78, 1.0, 1.72047),
    (95.296, 4.35, 1.618),  # 15
    (-15.778, 0.1, None),
    (11.402, 6.11, 1.497),
    (-26.716, 1.68, None),
    (730.497, 1.52, 1.59551),
    (10.04, 2.2, None),  # 20
    (44.121, 3.16, 1.53366),
    (-30.0, 0.1, None),
    (15.668, 5.0, 1.53366),
    (15.355, 3.0, None),
    (0.0, 0.3, 1.51633),  # 25
    (0.0, 0.7, None),  # 26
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
radius, thickness, index = ROWS[20]
out["f_element11"] = focal_length(build([(radius, thickness, index), (ROWS[21][0], 0.0, None)], first=21))
radius, thickness, index = ROWS[22]
out["f_element12"] = focal_length(build([(radius, thickness, index), (ROWS[23][0], 0.0, None)], first=23))
print(json.dumps(out))

"""Reproduction lens for a close object, 14 elements, 29.3 mm, magnification 0.4, NA 0.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it
DISTANCE = 21.8688  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-1.0, 4.75413e-05, -1.37198e-07, 0.0),
    6: (-0.789, 0.000196241, 6.37208e-07, 0.0),
    13: (0.0, -0.000103779, -5.55608e-07, 0.0),
    14: (-0.251, 1.73339e-06, 3.53019e-07, 0.0),
    18: (0.0, -0.000109187, 1.15659e-06, 0.0),
    19: (0.0, -0.000212928, 8.43884e-07, 0.0),
    24: (0.0, -0.000702693, 0.0, 0.0),
    25: (0.0, 0.000470862, 0.0, 0.0),
    26: (0.0, 0.000607403, -4.82564e-06, 0.0),
    27: (0.0, -0.000572039, 3.62103e-06, -2.75557e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (40.667, 12.54, 1.744),  # 1
    (110.182, 0.7, None),
    (56.524, 7.98, 1.854),
    (340.596, 19.31, None),
    (-15.539, 1.5, 1.5836),  # 5
    (15.144, 5.22, None),
    (20.286, 4.7, 1.497),
    (-15.19, 1.55, None),
    (-43.387, 2.25, 1.84666),
    (-15.214, 0.7, 1.72047),  # 10
    (103.583, 0.65, None),
    (0.0, -0.35, None),
    (18.24, 3.36, 1.53366),
    (-15.418, 0.3, None),
    (-16.568, 0.7, 1.72047),  # 15
    (47.648, 2.98, 1.618),
    (-21.174, 0.1, None),
    (25.501, 2.68, 1.497),
    (95.345, 0.25, None),
    (21.865, 2.78, 1.7859),  # 20
    (16.804, 2.01, None),
    (19.595, 2.27, 1.59551),
    (21.012, 5.1, None),
    (-73.182, 1.78, 1.53366),
    (-15.0, 1.15, None),  # 25
    (-14.873, 2.5, 1.53366),
    (17.238, 3.0, None),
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

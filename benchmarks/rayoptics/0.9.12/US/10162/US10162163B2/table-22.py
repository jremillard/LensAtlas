"""Reproduction lens for a close object, 10 elements, 13.1 mm, magnification 0.81, NA 0.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.66  # no value depends on it
DISTANCE = 17.9411  # of the object

ASPHERES = {  # surface: K, A4, A6
    4: (0.0, 4.08312e-05, -1.88966e-08),
    12: (-0.579, -2.47611e-05, 2.78355e-07),
    13: (0.0, 0.000152112, -1.20062e-07),
    17: (0.0, -0.000103934, 2.50226e-06),
    18: (0.0, 0.000308242, 7.28592e-06),
    19: (0.0, -0.000223467, 2.738e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (52.075, 4.41, 1.8086),  # 1
    (-41.203, 0.74, None),
    (93.85, 2.85, 1.497),
    (-27.831, 5.97, None),
    (11.037, 3.94, 1.618),  # 5
    (-17.959, 1.01, 1.71736),
    (9.255, 1.71, None),
    (0.0, 1.13, None),
    (-7.786, 1.5, 1.62588),
    (14.384, 3.5, 1.6779),  # 10
    (-14.292, 0.1, None),
    (11.464, 4.37, 1.497),
    (-15.725, 2.08, None),
    (20.07, 4.27, 1.76182),
    (-66.782, 0.88, None),  # 15
    (-32.952, 1.53, 1.53368),
    (-30.112, 1.68, None),
    (-7.257, 0.7, 1.53368),
    (15.178, 3.0, None),
    (0.0, 0.3, 1.5164),  # 20
    (0.0, 1.0, None),  # 21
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
radius, thickness, index = ROWS[15]
out["f_element9"] = focal_length(build([(radius, thickness, index), (ROWS[16][0], 0.0, None)], first=16))
radius, thickness, index = ROWS[17]
out["f_element10"] = focal_length(build([(radius, thickness, index), (ROWS[18][0], 0.0, None)], first=18))
print(json.dumps(out))

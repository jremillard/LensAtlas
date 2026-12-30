"""Reproduction lens for a close object, 11 elements, 13.26 mm, magnification 0.8, NA 0.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.66  # no value depends on it
DISTANCE = 17.4472  # of the object

ASPHERES = {  # surface: K, A4, A6
    5: (0.0, 6.00125e-05, 0.0),
    13: (-0.579, -5.74141e-05, 0.0),
    14: (0.0, 7.19502e-05, 0.0),
    19: (0.0, 0.000580084, 0.0),
    20: (0.0, 1.02743e-05, -9.27668e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (30.335, 1.0, 1.72503),  # 1
    (14.07, 3.48, 1.67117),
    (99.957, 2.44, None),
    (40.804, 3.54, 1.497),
    (-18.956, 9.61, None),  # 5
    (11.976, 3.07, 1.618),
    (-12.669, 0.7, 1.71736),
    (15.989, 0.77, None),
    (0.0, 3.12, None),
    (-13.213, 2.0, 1.61743),  # 10
    (20.439, 3.5, 1.65472),
    (-20.352, 0.91, None),
    (15.684, 4.5, 1.497),
    (-19.173, 0.5, None),
    (18.461, 4.48, 1.864),  # 15
    (-35.815, 0.86, None),
    (-47.078, 0.72, 1.55923),
    (16.643, 2.37, None),
    (-8.191, 0.7, 1.53368),
    (14.018, 3.0, None),  # 20
    (0.0, 0.3, 1.5164),
    (0.0, 1.0, None),  # 22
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
radius, thickness, index = ROWS[16]
out["f_element10"] = focal_length(build([(radius, thickness, index), (ROWS[17][0], 0.0, None)], first=17))
radius, thickness, index = ROWS[18]
out["f_element11"] = focal_length(build([(radius, thickness, index), (ROWS[19][0], 0.0, None)], first=19))
print(json.dumps(out))

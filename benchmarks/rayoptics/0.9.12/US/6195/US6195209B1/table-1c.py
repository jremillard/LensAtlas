"""Projection lens with small lateral color for a small panel, 13.4 mm, F/3, table 1C. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.6  # nm
STOP = 6
EPD = 0.67  # no value depends on it
DISTANCE = 991.436  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 6.8149e-07, 1.119e-08, -7.1594e-11, 5.3469e-14, 1.0217e-16, -6.2815e-20),
    2: (-0.87623, 1.9588e-05, -3.3366e-08, 1.6125e-09, -7.7623e-12, -1.5088e-14, 9.8917e-17),
    13: (0.0, 1.5546e-05, 2.0202e-08, -1.6352e-10, 6.803e-13, -1.2036e-15, 8.931e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (130.7027, 3.32, 1.49174),  # 1
    (10.9287, 18.25812, None),
    (-54.7993, 1.66, 1.497),
    (78.0558, 5.395, 1.7495),
    (-39.6992, 16.00627, None),  # 5
    (0.0, 16.66916, None),
    (-1557.545, 7.885, 1.497),
    (-20.3147, 1.66, 1.80518),
    (-49.6442, 0.415, None),
    (55.6114, 8.3, 1.497),  # 10
    (-34.2137, 0.415, None),
    (1158.2491, 4.98, 1.49174),
    (-43.3343, 4.88391, None),
    (0.0, 30.0, 1.5168),
    (0.0, 2.75, 1.45846),  # 15
    (0.0, 4.35566, None),  # 16
]


def build(table, distance=1e10):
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
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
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
out["magnification"] = magnification(lens)
print(json.dumps(out))

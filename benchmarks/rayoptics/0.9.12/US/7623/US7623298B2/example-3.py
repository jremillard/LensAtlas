"""Zoom lens, 13 elements, 5.2 to 34.99 mm, f/3.82 to 5.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 0.26  # no value depends on it

POSITIONS = {  # d8, d13, d20, d23, d26, d28
    1: (18.3932, 0.5, 5.417, 1.0, 17.2136, 0.896969),
    2: (7.6102, 1.6541, 0.5, 1.5933, 31.1264, 0.89696),
    3: (0.5, 17.5777, 0.5, 20.1524, 3.7874, 0.896993),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.000233, -1.75e-06, 9.16e-09, -1.91e-11),
    2: (0.0, 0.000228, 4.09e-08, -1.48e-08, 2.12e-10),
    9: (0.0, -4.95e-05, 1.07e-08, -5.92e-10, 3.06e-12),
    14: (0.0, 0.000194, -4.86e-06, 3.7e-07, -1.71e-08),
    21: (0.0, -0.000321, 1.03e-06, 2.34e-07, -7.55e-09),
    24: (0.0, 0.000113, 2.21e-06, -1.12e-07, 2.76e-09),
}  # fmt: skip


def rows(d8, d13, d20, d23, d26, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (83.828, 1.01, 1.864),  # 1
        (12.114, 5.9, None),
        (0.0, 7.0, 1.92286),
        (0.0, 7.0, 1.92286),
        (0.0, 0.1, None),  # 5
        (56.037, 1.0, 1.834),
        (15.676, 1.69, 1.80518),
        (25.772, d8, None),
        (18.579, 2.83, 1.8061),
        (-67.128, 0.42, None),  # 10
        (49.021, 1.0, 1.84666),
        (19.459, 3.91, 1.497),
        (-17.736, d13, None),
        (-13.836, 1.54, 1.8061),
        (9.306, 0.1, None),  # 15
        (8.652, 2.3, 1.80809),
        (-29.054, 0.5, None),
        (0.0, 0.5, None),
        (-18.647, 1.0, 1.744),
        (12.168, d20, None),  # 20
        (13.985, 3.11, 1.497),
        (-6.5, 1.0, 1.80518),
        (-9.513, d23, None),
        (138.772, 2.88, 1.48749),
        (-7.595, 1.0, 1.7495),  # 25
        (-14.566, d26, None),
        (0.0, 0.8, 1.5),
        (0.0, d28, None),  # 28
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

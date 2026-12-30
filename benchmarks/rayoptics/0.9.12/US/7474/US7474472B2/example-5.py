"""Zoom lens, 7 elements, 7.99 to 22.99 mm, f/1.86 to 2.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.4  # no value depends on it

POSITIONS = {  # d3, d9, d11, d13
    1: (16.93, 6.36, 1.95, 2.95),
    2: (8.07, 6.18, 3.61, 4.14),
    3: (1.1, 14.52, 8.43, 1.79),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.25228e-05, -1.68857e-07, 5.23426e-09, -1.91214e-11, -2.14972e-12, 2.50471e-14),
    4: (-2.274, -0.000131273, -6.67025e-06, 3.40034e-08, -7.37366e-09, 0.0, 0.0),
    5: (0.0, -0.000271343, -3.88226e-06, -1.41496e-07, -1.8e-09, 0.0, 0.0),
    10: (-2.888, -0.000304589, -1.11767e-05, -5.04355e-07, 0.0, 0.0, 0.0),
    11: (0.0, -0.000715384, -1.94625e-05, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, 0.000896159, 5.87184e-06, -2.49866e-07, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d11, d13):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-145.383, 0.9, 1.6935),  # 1
        (8.65, 2.0, 2.00069),
        (10.651, d3, None),
        (12.185, 2.26, 1.7432),
        (81.448, 0.8, None),  # 5
        (0.0, 0.2, None),
        (111.218, 0.55, 1.84666),
        (8.992, 2.5, 1.883),
        (-45.34, d9, None),
        (11.124, 2.0, 1.6935),  # 10
        (21.087, d11, None),
        (-13.435, 1.0, 1.68893),
        (-21.718, d13, None),
        (0.0, 0.74, 1.54771),
        (0.0, 0.5, None),  # 15
        (0.0, 0.5, 1.51633),
        (0.0, 0.5, None),  # 17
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

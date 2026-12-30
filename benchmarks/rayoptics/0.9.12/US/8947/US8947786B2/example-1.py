"""Zoom lens, 10 elements, 4.01 to 15.26 mm, f/1.55 to 3.60. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.2  # no value depends on it

POSITIONS = {  # d10, d11, d19
    1: (21.04, 16.36, 5.0),
    2: (2.17, 8.53, 12.83),
    3: (2.97, 0.69, 20.67),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    12: (1.42133, 7.71911e-05, -0.000179255, 1.15076e-05, -1.56358e-06, -6.04602e-07, 2.4218e-08, 2.77702e-08, -4.09355e-09, -3.59925e-10, -1.87049e-11, 1.99772e-11, 6.51423e-13, -1.61898e-13, -4.39565e-14, -2.61944e-15, 4.02202e-16, 2.08253e-16, -2.00705e-17),
    13: (-271620.0, 9.53577e-05, 0.00032517, -0.000101143, 2.36074e-05, -1.55662e-06, -2.02458e-07, -5.52251e-09, 5.68892e-09, 5.71788e-10, -1.23435e-10, 4.09587e-12, -2.64642e-12, 1.00535e-13, 3.79871e-14, 2.42922e-15, -2.06388e-16, -1.01262e-16, 7.63321e-18),
}  # fmt: skip


def rows(d10, d11, d19):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (36.3719, 2.31, 1.7859),  # 1
        (12.7413, 4.36, None),
        (46.1746, 0.99, 1.90366),
        (12.2077, 5.26, None),
        (-24.5543, 0.96, 1.603),  # 5
        (0.0, 0.1, None),
        (32.0979, 3.6, 1.84666),
        (-32.0979, 0.33, None),
        (-25.5735, 0.9, 1.717),
        (-122.1715, d10, None),  # 10
        (0.0, d11, None),
        (12.3113, 3.9, 1.56865),
        (540.2259, 0.15, None),
        (30.5183, 0.8, 1.72916),
        (14.352, 5.44, 1.497),  # 15
        (-14.352, 0.1, None),
        (41.1003, 1.14, 1.801),
        (7.09, 6.1, 1.497),
        (0.0, d19, None),
        (0.0, 1.5, 1.51633),  # 20
        (0.0, 5.03, None),  # 21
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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

"""Zoom lens, 8 elements, 36.1 to 81.6 mm, f/3.6 to 7.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d17
    1: (13.8, 12.69, 10.51197),
    2: (3.0, 8.98, 24.5017),
    3: (2.24, 2.45, 49.10855),
}

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    3: (0.0, 3.134e-05, -6.019e-06, -7.611e-06, 1.1e-07, -3.365e-08, -7.199e-10, 9.151e-11, 3.385e-12, -4.708e-13, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    16: (0.0, -0.0368, 2.39e-05, -6.623e-05, 9.441e-07, -3.254e-09, -2.797e-08, -1.453e-09, 2.333e-10, -1.169e-11, 0.0, 2.767e-13, 0.0, -2.13e-15, 0.0, 2.362e-20),
}  # fmt: skip


def rows(d4, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-108.2, 1.99, 1.72),  # 1
        (28.03, 1.0, None),
        (21.52, 3.06, 1.68893),
        (40.65, d4, None),
        (35.11, 3.81, 1.57135),  # 5
        (-59.17, 0.69, None),
        (16.18, 3.28, 1.57135),
        (107.77, 1.0, None),
        (-54.48, 4.36, 1.84666),
        (18.17, 0.47, None),  # 10
        (37.62, 4.86, 1.68893),
        (-26.25, 0.7, None),
        (0.0, d13, None),
        (-31.17, 3.53, 1.68893),
        (-15.47, 2.86, None),  # 15
        (-69.69, 1.4, 1.66672),
        (-86.9, d17, None),  # 17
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
                coefs=[0.0, *terms],  # starts with r^1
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

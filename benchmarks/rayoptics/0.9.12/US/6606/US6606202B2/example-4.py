"""Zoom lens, 12 elements, 4.31 to 42.12 mm, f/1.65 to 2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.22  # no value depends on it

POSITIONS = {  # d5, d12, d19, d22, d24
    1: (1.03, 20.81, 3.82, 3.02, 1.785848),
    2: (3.9, 17.94, 3.21, 3.63, 1.785018),
    3: (15.37, 6.46, 1.13, 5.71, 1.78608),
    4: (20.15, 1.68, 4.14, 2.7, 1.785705),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (-0.78389, -2.9588e-06, -2.9295e-07, 1.155e-08, -3.5684e-11),
    20: (0.58552, -4.251e-05, 9.2171e-07, 1.1404e-08, -7.2359e-10),
}  # fmt: skip


def rows(d5, d12, d19, d22, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (44.565, 1.45, 1.84666),  # 1
        (25.04, 7.24, 1.48749),
        (-203.743, 0.2, None),
        (21.679, 3.65, 1.7725),
        (59.17, d5, None),  # 5
        (82.998, 0.6, 1.84666),
        (5.153, 2.53, None),
        (-14.931, 0.5, 1.83481),
        (45.695, 0.41, None),
        (12.315, 2.71, 1.84666),  # 10
        (-11.907, 0.5, 1.48749),
        (18.654, d12, None),
        (0.0, 3.3, None),
        (11.96, 2.05, 1.8061),
        (145.708, 3.12, None),  # 15
        (18.859, 0.5, 1.84666),
        (6.813, 2.94, 1.48749),
        (-59.298, 1.11, None),
        (0.0, d19, None),
        (14.619, 2.4, 1.7433),  # 20
        (-14.858, 0.5, 1.84666),
        (-202.34, d22, None),
        (0.0, 3.6, 1.51633),
        (0.0, d24, None),  # 24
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))

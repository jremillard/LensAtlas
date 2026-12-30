"""Zoom lens, 11 elements, 1 to 10 mm, f/1.65 to 1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d15, d23
    1: (0.19, 5.35, 2.88, 0.539184),
    2: (3.24, 2.3, 2.36, 1.062066),
    3: (5.27, 0.27, 2.88, 0.547746),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (9.793, -0.003707, 0.003379, -0.001152, -0.0004489),
    20: (-0.143, 0.01004, 0.0009089, -0.0001559, -2.526e-05),
}  # fmt: skip


def rows(d5, d11, d15, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (10.876, 0.321, 1.80518),  # 1
        (5.631, 1.16, 1.60311),
        (-32.694, 0.035, None),
        (6.601, 0.571, 1.6968),
        (15.12, d5, None),  # 5
        (6.05, 0.142, 1.883),
        (1.679, 0.703, None),
        (-2.707, 0.142, 1.6968),
        (2.918, 0.178, None),
        (3.235, 0.392, 1.84666),  # 10
        (-23.215, d11, None),
        (0.0, 0.267, None),
        (112.15, 0.714, 1.60342),
        (-1.888, 0.142, 1.804),
        (-6.647, d15, None),  # 15
        (3.724, 0.642, 1.48749),
        (-7.678, 0.026, None),
        (5.683, 0.178, 1.84666),
        (2.652, 0.821, 1.48749),
        (-4.896, 0.714, None),  # 20
        (0.0, 0.446, 1.51633),
        (0.0, 3.571, 1.60342),
        (0.0, d23, None),  # 23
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

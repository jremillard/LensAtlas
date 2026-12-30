"""Zoom lens, 14 elements, 1 to 15.56 mm, f/1.45 to 2.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d21, d34
    1: (0.17, 7.43, 2.16, 0.302386),
    2: (6.17, 1.43, 1.22, 1.241089),
    3: (7.32, 0.28, 2.2, 0.272263),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    26: (-8.511, 0.001358, -0.0003565, 0.0003843, -4.533e-05),
}  # fmt: skip


def rows(d5, d13, d21, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (16.744, 0.34, 1.84666),  # 1
        (8.08, 1.04, 1.603112),
        (-52.675, 0.04, None),
        (6.788, 0.65, 1.712995),
        (16.145, d5, None),  # 5
        (11.275, 0.16, 1.882997),
        (1.652, 0.69, None),
        (-4.456, 0.14, 1.882997),
        (23.809, 0.11, None),
        (3.944, 0.5, 1.84666),  # 10
        (-6.752, 0.01, None),
        (-6.014, 0.12, 1.774299),
        (22.181, d13, None),
        (0.0, 0.35, None),
        (-75.499, 0.16, 1.603112),  # 15
        (3.992, 0.42, None),
        (-11.584, 0.32, 1.60342),
        (-5.605, 0.04, None),
        (4.523, 1.06, 1.60342),
        (-4.495, 0.16, 1.834807),  # 20
        (-12.558, d21, None),
        (3.954, 0.87, 1.48749),
        (-13.219, 0.04, None),
        (7.326, 0.16, 1.84666),
        (2.531, 1.06, 1.48749),  # 25
        (-6.095, 0.35, None),
        (0.0, 0.35, 1.51633),
        (0.0, 0.53, None),
        (0.0, 0.14, 1.55),
        (0.0, 0.28, 1.52),  # 30
        (0.0, 3.54, 1.58913),
        (0.0, 0.1, 1.55),
        (0.0, 0.14, 1.51633),
        (0.0, d34, None),  # 34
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

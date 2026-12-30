"""Zoom lens, 7 elements, 5.6 to 21.39 mm, f/2.8 to 6.01. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.28  # no value depends on it

POSITIONS = {  # d4, d12, d16
    1: (18.08, 4.02, 0.5026),
    2: (3.56, 21.78, 0.477912),
    3: (2.49, 26.79, 0.458956),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.7266, 0.00106844, 4.12539e-06, -4.57521e-07, 1.16819e-08),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (56.335, 1.7, 1.6935),  # 1
        (4.974, 3.49, None),
        (9.269, 1.85, 1.84666),
        (13.65, d4, None),
        (0.0, 0.7, None),  # 5
        (14.159, 2.15, 1.719995),
        (-39.252, 0.1, None),
        (6.742, 2.45, 1.603112),
        (-13.884, 1.9, 1.8061),
        (5.305, 1.6, None),  # 10
        (70.397, 1.6, 1.772499),
        (-21.912, d12, None),
        (21.213, 1.6, 1.48749),
        (-35.146, 5.0, None),
        (0.0, 0.81, 1.51633),  # 15
        (0.0, d16, None),  # 16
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

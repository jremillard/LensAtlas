"""Zoom lens, 11 elements, 38.1 to 150.7 mm, f/4.95 to 12.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d16, d22
    1: (0.56, 5.45, 10.24, 8.413708),
    2: (3.24, 5.15, 6.73, 21.090741),
    3: (13.24, 5.9, 0.81, 68.285754),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -4.59133e-05, -7.0395e-07, -1.78135e-09),
}  # fmt: skip


def rows(d4, d9, d16, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (-20.747, 0.9, 1.84666),  # 1
        (-28.592, 0.12, None),
        (34.207, 2.4, 1.48749),
        (-34.207, d4, None),
        (-30.633, 0.7, 1.804),  # 5
        (175.206, 1.22, None),
        (571.45, 1.4, 1.84666),
        (-37.312, 0.7, None),
        (0.0, d9, None),
        (-11.752, 0.9, 1.66532),  # 10
        (-25.476, 1.31, None),
        (-34.469, 1.95, 1.48749),
        (-11.041, 0.62, None),
        (24.008, 0.8, 1.84666),
        (14.37, 4.0, 1.51633),  # 15
        (-30.964, d16, None),
        (-39.262, 2.65, 1.84666),
        (-16.618, 0.13, None),
        (-19.485, 1.15, 1.772499),
        (94.444, 4.47, None),  # 20
        (-14.178, 1.3, 1.772499),
        (-50.927, d22, None),  # 22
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

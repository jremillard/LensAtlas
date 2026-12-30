"""Zoom lens, 6 elements, 5.93 to 11.86 mm, f/2.49 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d11, d13, d15
    1: (7.12, 2.95, 1.0, 0.600151),
    2: (3.78, 1.1, 6.2, 0.602955),
    3: (0.88, 0.48, 9.71, 0.619611),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-777.277, -0.00120138, 0.000143807, -8.13715e-06, 1.87133e-07),
    6: (-23.8206, 1.13757e-06, -0.000134884, 2.17279e-05, 3.36371e-06),
    7: (-1.77778, 0.000970736, 2.10087e-06, 4.64865e-06, 5.30854e-06),
    11: (0.302269, 0.00242257, -0.00041271, -1.35887e-05, 1.6814e-05),
    13: (0.437899, -0.00366696, 0.000424352, -9.46709e-05, 5.7395e-06),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (18.708, 0.8, 1.696797),  # 1
        (7.473, 11.0, None),
        (20.885, 2.0, 1.49171),
        (-40.235, d4, None),
        (0.0, 0.7, None),  # 5
        (26.74, 1.7, 1.49171),
        (-9.798, 0.15, None),
        (13.824, 2.77, 1.84666),
        (5.059, 0.3, None),
        (5.955, 1.8, 1.49171),  # 10
        (-4.398, d11, None),
        (-20.197, 0.8, 1.49171),
        (3.82, d13, None),
        (0.0, 0.6, 1.51633),
        (0.0, d15, None),  # 15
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

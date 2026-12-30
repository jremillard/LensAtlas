"""Zoom lens, 10 elements, 28.8 to 82.5 mm, f/4.1 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d12, d16, d20
    1: (1.5, 11.28, 7.0, 5.0, 37.675237),
    2: (6.027, 5.427, 3.0, 2.5, 52.025884),
    3: (15.774, 1.5, 1.0, 0.5, 57.951068),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -8.6073e-08, -9.6418e-11, -1.4259e-13),
    6: (0.0, -1.382e-05, 0.0, 0.0),
    8: (0.0, -2.6718e-05, 4.0342e-08, 1.306e-09),
    9: (0.0, -4.5869e-05, 1.8981e-08, 1.9735e-09),
    10: (0.0, -2.1466e-05, 6.4402e-08, -6.0869e-10),
    11: (0.0, -4.5505e-05, 6.552e-08, -1.4962e-09),
    13: (0.0, 3.3869e-06, 7.0188e-08, 2.3429e-09),
    16: (0.0, 3.0011e-05, 1.8399e-07, 2.5275e-09),
    17: (0.0, -3.4439e-05, 5.1232e-08, 5.637e-11),
}  # fmt: skip


def rows(d5, d11, d12, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (64.316, 1.2, 1.84666),  # 1
        (42.904, 6.5, 1.67),
        (361.175, 0.1, None),
        (27.59, 4.0, 1.6968),
        (39.78, d5, None),  # 5
        (48.447, 1.7, 1.85),
        (11.953, 6.0, None),
        (472.775, 2.5, 1.72),
        (20.713, 1.5, None),
        (30.876, 2.5, 1.80518),  # 10
        (454.37, d11, None),
        (0.0, d12, None),
        (18.031, 6.0, 1.51823),
        (-37.982, 0.2, None),
        (-34.529, 2.0, 1.6815),  # 15
        (-77.478, d16, None),
        (31.083, 3.0, 1.51823),
        (-32.429, 1.5, None),
        (49.174, 2.0, 1.84666),
        (17.626, d20, None),  # 20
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

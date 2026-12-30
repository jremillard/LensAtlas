"""Zoom lens, 8 elements, 30.9 to 87.5 mm, f/4.6 to 10.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d16
    1: (10.73, 6.456515),
    2: (3.39, 33.523997),
    3: (1.3, 55.383223),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, 9.0415e-05, 2.71523e-07, 1.43514e-08, -9.05109e-11),
}  # fmt: skip


def rows(d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (14.19, 1.82, 1.622992),  # 1
        (42.058, 0.72, None),
        (-19.094, 1.5, 1.806098),
        (17.846, 0.4, None),
        (55.703, 2.63, 1.72342),  # 5
        (-19.459, 0.2, None),
        (62.723, 2.15, 1.48749),
        (-17.568, 0.9, 1.882997),
        (-33.482, 1.1, None),
        (0.0, 1.0, None),  # 10
        (-1134.012, 2.2, 1.48749),
        (-14.203, d12, None),
        (-83.449, 2.75, 1.58306),
        (-40.201, 4.54, None),
        (-9.213, 1.2, 1.712995),  # 15
        (-42.546, d16, None),  # 16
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

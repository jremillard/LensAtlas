"""Zoom lens, 11 elements, 36.2 to 101.3 mm, f/4.65 to 6.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d15, d20
    1: (1.6, 11.243, 6.886945),
    2: (9.263, 5.138, 22.685633),
    3: (13.351, 0.8, 49.870513),
}

ASPHERES = {  # surface: K, A4, A6
    15: (-1.6526, -3.3961e-05, -9.5783e-08),
    19: (0.0917, 2.7982e-05, 1.5301e-07),
}  # fmt: skip


def rows(d5, d15, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (29.4871, 1.0, 1.85026),  # 1
        (16.7607, 3.0, 1.6516),
        (24.5303, 0.15, None),
        (16.4144, 3.0, 1.60311),
        (46.839, d5, None),  # 5
        (-16.6003, 0.8, 1.7725),
        (33.9165, 0.9389, None),
        (41.7858, 2.0, 1.84666),
        (-26.1098, 1.0, None),
        (0.0, 1.0, None),  # 10
        (33.6148, 2.2, 1.60311),
        (-28.8448, 0.5231, None),
        (-17.6954, 0.8, 1.78472),
        (30.9694, 2.8, 1.60311),
        (-12.171, d15, None),  # 15
        (-67.6147, 4.2, 1.80518),
        (-17.2596, 1.0, 1.7725),
        (139.7842, 4.4, None),
        (-16.1831, 1.2, 1.7725),
        (-40.4614, d20, None),  # 20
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

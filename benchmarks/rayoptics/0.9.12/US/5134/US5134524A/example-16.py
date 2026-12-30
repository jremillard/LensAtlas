"""Zoom lens, 8 elements, 1 to 5.56 mm, f/1.8 to 2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d9, d12, d18
    1: (0.17, 1.87, 1.13, 1.002145),
    2: (1.91, 0.81, 0.83, 1.29505),
    3: (2.94, 0.18, 1.17, 0.952474),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -0.003676, -0.0006314, -9.493e-05),
    4: (0.0, 0.003232, -4.399e-05, -2.333e-06),
    11: (0.0, -0.04587, -0.01552, -0.002335),
    16: (0.0, 0.0248, -0.008002, -0.07749),
}  # fmt: skip


def rows(d4, d9, d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (5.517, 0.139, 1.78472),  # 1
        (2.921, 0.107, None),
        (2.36, 0.731, 1.60311),
        (-8.165, d4, None),
        (-57.596, 0.086, 1.7495),  # 5
        (0.833, 0.27, None),
        (-1.439, 0.086, 1.53172),
        (1.073, 0.247, 1.80518),
        (-7.825, d9, None),
        (0.0, 0.1, None),  # 10
        (1.655, 0.301, 1.51633),
        (-28.491, d12, None),
        (2.09, 0.086, 1.84666),
        (1.047, 0.016, None),
        (1.106, 0.462, 1.60311),  # 15
        (-2.45, 0.537, None),
        (0.0, 0.645, 1.51633),
        (0.0, d18, None),  # 18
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

"""Zoom lens, 6 elements, 4.507 to 12.894 mm, f/2.64 to 4.54. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d10, d12, d18
    1: (13.30618, 1.5, 4.74901, 1.27824),
    2: (4.75184, 3.08274, 9.41971, 1.26808),
    3: (1.5, 2.7, 14.70741, 1.27439),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.0010701, 5.8959e-06, -2.3038e-06),
    7: (0.0, -0.0010831, -2.1195e-05, -2.0599e-06),
    13: (0.0, 6.5428e-07, -4.8351e-05, 2.5499e-06),
}  # fmt: skip


def rows(d4, d10, d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-150.131, 0.7, 1.7432),  # 1
        (4.9004, 2.4176, None),
        (10.7774, 2.0, 1.84666),
        (26.6528, d4, None),
        (0.0, 0.8, None),  # 5
        (0.0, -0.1, None),
        (4.672, 2.2, 1.7432),
        (-31.5317, 0.2, None),
        (11.5148, 0.7, 1.84666),
        (3.5872, d10, None),  # 10
        (12.2101, 1.2, 1.6968),
        (60.4963, d12, None),
        (14.2283, 1.3, 1.7432),
        (0.0, 0.6, 1.7432),
        (0.0, 0.1, 1.51633),  # 15
        (0.0, 1.3, None),
        (0.0, 0.75, 1.51633),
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

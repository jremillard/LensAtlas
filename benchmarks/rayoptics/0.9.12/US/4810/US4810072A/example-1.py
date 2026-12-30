"""Zoom lens, 11 elements, 29 to 67.8 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d19, d20, d23
    1: (28.532, 0.104, 1.54, 35.127236),
    2: (9.264, 5.859, 9.54, 35.106963),
    3: (1.022, 11.614, 17.54, 35.084602),
}

ASPHERES = {  # surface: K, A4, A6
    19: (0.0, -1.25144e-06, -1.97423e-08),
}  # fmt: skip


def rows(d8, d19, d20, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (57.1, 5.0, 1.60311),  # 1
        (-464.79, 0.12, None),
        (1373.26, 1.75, 1.804),
        (19.05, 5.5, None),
        (-3259.04, 1.36, 1.804),  # 5
        (52.83, 2.36, None),
        (30.66, 2.73, 1.80518),
        (92.38, d8, None),
        (28.25, 2.9, 1.6968),
        (235.1, 1.5, None),  # 10
        (0.0, 0.45, None),
        (25.19, 2.8, 1.6968),
        (113.27, 0.12, None),
        (22.26, 2.7, 1.60311),
        (36.19, 1.56, None),  # 15
        (-105.64, 2.69, 1.84666),
        (15.7, 2.08, None),
        (116.71, 2.49, 1.71736),
        (-30.33, d19, None),
        (0.0, d20, None),  # 20
        (-66.953, 1.2, 1.804),
        (97.621, 4.0, 1.54072),
        (-39.134, d23, None),  # 23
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

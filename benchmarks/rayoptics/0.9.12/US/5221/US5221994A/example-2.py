"""Zoom lens, 12 elements, 1 to 9.5 mm, f/1.8 to 2.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d15, d20, d22
    1: (0.13, 3.22, 1.09, 0.82, 0.8406431),
    2: (1.95, 1.4, 0.56, 1.35, 0.8488443),
    3: (3.17, 0.18, 1.32, 0.59, 0.8572487),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.01569, 0.007223, -0.003273),
}  # fmt: skip


def rows(d5, d10, d15, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (5.667, 0.163, 1.80518),  # 1
        (3.283, 1.09, 1.58913),
        (-19.526, 0.032, None),
        (2.877, 0.327, 1.6223),
        (4.255, d5, None),  # 5
        (3.424, 0.098, 1.883),
        (1.052, 0.589, None),
        (-1.325, 0.082, 1.51823),
        (1.727, 0.295, 1.84666),
        (24.237, d10, None),  # 10
        (0.0, 0.245, None),
        (2.575, 0.623, 1.58313),
        (-2.496, 0.037, None),
        (-2.186, 0.114, 1.7859),
        (-4.754, d15, None),  # 15
        (4.095, 0.114, 1.84666),
        (1.566, 0.623, 1.5231),
        (-2.926, 0.024, None),
        (3.008, 0.278, 1.51633),
        (9.745, d20, None),  # 20
        (0.0, 0.819, 1.51633),
        (0.0, d22, None),  # 22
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

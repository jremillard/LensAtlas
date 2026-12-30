"""Zoom lens, 11 elements, 1 to 10 mm, f/1.85 to 2.52. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d15, d20
    1: (0.17, 2.55, 1.34, 0.8597684),
    2: (1.68, 1.05, 0.5, 1.688845),
    3: (2.6, 0.12, 1.34, 0.8655466),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-1.02907, 0.00294146, -0.00131196, 0.00306659, -0.0015057),
    16: (-1.25939, 0.0211836, -0.0667059, 0.196102, -0.169445),
}  # fmt: skip


def rows(d5, d10, d15, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (9.944, 0.17, 1.846659),  # 1
        (3.667, 1.17, 1.693501),
        (-28.29, 0.04, None),
        (3.401, 0.64, 1.772499),
        (10.226, d5, None),  # 5
        (9.79, 0.12, 1.882997),
        (0.981, 0.47, None),
        (-1.335, 0.12, 1.651597),
        (1.435, 0.46, 1.846659),
        (-14.988, d10, None),  # 10
        (1.37, 0.63, 1.6691),
        (-25.678, 0.17, None),
        (0.0, 0.2, None),
        (1.581, 0.12, 1.922862),
        (1.026, d15, None),  # 15
        (1.686, 0.61, 1.583126),
        (-1.599, 0.12, 1.846659),
        (-3.743, 0.18, None),
        (0.0, 0.85, 1.51633),
        (0.0, d20, None),  # 20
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

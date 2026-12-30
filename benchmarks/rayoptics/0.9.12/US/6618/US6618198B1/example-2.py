"""Zoom lens for reflex cameras, 10 elements, 29.04 to 81.87 mm, f/4.1 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d15, d19, d20
    1: (32.92, 2.14, 11.38, 0.0, 40.67076),
    2: (9.94, 7.22, 6.3, 12.96, 40.66039),
    3: (1.2, 12.29, 1.23, 25.93, 40.70671),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    19: (0.0, 1.495083e-05, 7.974152e-08, -1.602771e-10, 3.818354e-13),
}  # fmt: skip


def rows(d6, d11, d15, d19, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (61.487, 1.8, 1.6968),  # 1
        (27.511, 5.06, None),
        (307.265, 1.5, 1.6968),
        (26.277, 1.9, None),
        (24.934, 2.73, 1.84666),  # 5
        (34.627, d6, None),
        (25.731, 1.3, 1.80518),
        (15.576, 5.0, 1.55963),
        (-55.177, 0.15, None),
        (26.449, 2.0, 1.6968),  # 10
        (89.109, d11, None),
        (0.0, 1.75, None),
        (-31.195, 1.7, 1.84666),
        (-15.143, 1.1, 1.60562),
        (38.686, d15, None),  # 15
        (93.992, 1.3, 1.84666),
        (32.153, 1.6, None),
        (33.217, 4.0, 1.51633),
        (-39.152, d19, None),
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

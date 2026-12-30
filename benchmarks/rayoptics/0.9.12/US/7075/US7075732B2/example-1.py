"""Zoom lens, 8 elements, 5.78 to 22.5 mm, f/2.85 to 4.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.29  # no value depends on it

POSITIONS = {  # d6, d14, d16, d20
    1: (31.27, 5.77, 5.27, 1.077809),
    2: (11.71, 13.82, 6.22, 1.076633),
    3: (3.43, 33.94, 3.79, 1.039496),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.842, -6.74445e-07, -2.55662e-07, -4.63462e-10, -3.76434e-11),
    8: (-0.85, -1.89434e-05, -7.45889e-08, 0.0, 0.0),
    14: (-0.429, 6.19289e-05, 6.31162e-08, 4.88137e-08, 0.0),
}  # fmt: skip


def rows(d6, d14, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (36.86, 1.2, 1.741),  # 1
        (11.241, 3.12, None),
        (20.005, 1.3, 1.7433),
        (8.091, 3.98, None),
        (15.491, 3.01, 1.84666),  # 5
        (33.328, d6, None),
        (0.0, 0.8, None),
        (16.975, 1.58, 1.6935),
        (38.888, 0.28, None),
        (9.759, 4.61, 1.72),  # 10
        (47.955, 0.89, 1.84666),
        (7.899, 1.51, None),
        (22.43, 2.8, 1.48749),
        (-19.802, d14, None),
        (20.122, 2.85, 1.497),  # 15
        (-152.133, d16, None),
        (0.0, 1.3, 1.54771),
        (0.0, 0.8, None),
        (0.0, 0.5, 1.51633),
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

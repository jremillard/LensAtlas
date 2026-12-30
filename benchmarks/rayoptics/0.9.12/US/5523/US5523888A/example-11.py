"""Zoom lens, 13 elements, 28.8 to 101.5 mm, f/4.3 to 9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d17, d23
    1: (9.3, 0.86, 9.21, 6.194503),
    2: (5.64, 5.2, 3.96, 22.945768),
    3: (0.71, 8.97, 1.05, 49.504723),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (4.711, -8.846e-05, -3.733e-07, -4.433e-09),
    15: (-2.631, -0.0001203, 1.755e-07, -1.028e-09),
}  # fmt: skip


def rows(d5, d9, d17, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (90.26, 3.0, 1.51633),  # 1
        (-55.45, 0.75, None),
        (-34.98, 1.2, 1.804),
        (17.23, 3.35, 1.84665),
        (74.82, d5, None),  # 5
        (16.04, 1.0, 1.84665),
        (11.7, 4.3, 1.48749),
        (-20.39, 1.0, 1.84665),
        (-28.11, d9, None),
        (0.0, 3.5, None),  # 10
        (-24.12, 2.3, 1.80518),
        (-47.22, 0.33, None),
        (-38.22, 1.2, 1.65159),
        (1021.77, 5.08, 1.74319),
        (-13.86, 0.3, None),  # 15
        (-19.02, 2.5, 1.51633),
        (-15.76, d17, None),
        (-31.65, 2.3, 1.84665),
        (-20.36, 0.73, None),
        (-24.73, 1.3, 1.69679),  # 20
        (-1409.3, 3.58, None),
        (-22.15, 1.5, 1.77249),
        (119.15, d23, None),  # 23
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

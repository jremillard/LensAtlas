"""Zoom lens, 12 elements, 2.85 to 9.82 mm, f/1.4 to 2.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.14  # no value depends on it

POSITIONS = {  # d7, d8, d17
    1: (20.98, 8.55, 0.5),
    2: (7.69, 3.27, 3.76),
    3: (0.5, 0.5, 9.82),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.0, -8.83781e-05, -5.35461e-07, 1.44171e-08),
    10: (0.0, 0.000145897, -2.23625e-07, 2.28924e-08),
    17: (0.0, 3.61815e-05, 2.10254e-06, -1.12172e-07),
}  # fmt: skip


def rows(d7, d8, d17):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (46.138, 0.85, 1.816),  # 1
        (7.781, 4.56, None),
        (-51.782, 0.8, 1.497),
        (21.674, 2.61, None),
        (-14.787, 0.8, 1.43875),  # 5
        (12.797, 3.5, 1.6134),
        (-24.117, d7, None),
        (0.0, d8, None),
        (11.123, 3.3, 1.59522),
        (-29.815, 0.9, None),  # 10
        (-31.373, 0.8, 1.51633),
        (10.705, 4.2, 1.59522),
        (-16.309, 0.15, None),
        (23.424, 0.8, 1.834),
        (5.425, 4.4, 1.59522),  # 15
        (-7.147, 0.8, 1.6134),
        (115.045, d17, None),
        (33.505, 0.5, 1.734),
        (5.798, 2.5, 1.61272),
        (-89.669, 0.5, None),  # 20
        (0.0, 2.0, 1.51633),
        (0.0, 2.5, None),
        (0.0, 0.5, None),  # 23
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

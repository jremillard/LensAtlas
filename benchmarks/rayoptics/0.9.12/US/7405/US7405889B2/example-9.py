"""Zoom lens, 5 elements, 5.95 to 17.05 mm, f/3.15 to 5.39. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d9
    1: (12.66, 8.95),
    2: (5.55, 12.66),
    3: (1.37, 18.92),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.704, 0.00020191, -1.9189e-07, 1.2031e-08, -7.4178e-10),
    6: (-3.132, 0.00333055, -4.83274e-05, -3.28992e-06, 4.12519e-07),
    9: (-10.671, 0.00203797, 0.000337686, -4.96072e-05, 5.80349e-06),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (37.691, 1.2, 1.80495),  # 1
        (4.362, 2.33, None),
        (8.294, 1.62, 1.84666),
        (16.326, d4, None),
        (0.0, -0.26, None),  # 5
        (4.623, 4.23, 1.51603),
        (100.0, 1.09, 1.8081),
        (8.719, 1.13, 1.51603),
        (-25.844, d9, None),
        (0.0, 0.76, 1.54771),  # 10
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.37, None),  # 13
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

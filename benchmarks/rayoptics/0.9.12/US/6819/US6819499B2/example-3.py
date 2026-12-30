"""Zoom lens, 8 elements, 4.374 to 12.649 mm, f/2.31 to 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.22  # no value depends on it

POSITIONS = {  # d6, d14
    1: (15.02, 1.0),
    2: (6.19, 5.8),
    3: (1.0, 13.87),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -0.000575781, -2.01153e-06, -2.60007e-07, -3.72946e-10),
    8: (0.0, -0.000280524, -1.61468e-06, -1.94898e-08, -1.27601e-10),
    15: (0.0, -0.000270433, 1.36913e-05, -6.86548e-07, 1.27612e-08),
}  # fmt: skip


def rows(d6, d14):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (20.947, 0.95, 1.6968),  # 1
        (6.794, 3.43, None),
        (25.746, 0.7, 1.7859),
        (6.745, 2.48, None),
        (13.847, 2.1, 1.80518),  # 5
        (102.749, d6, None),
        (0.0, 0.7, None),
        (8.691, 3.92, 1.60311),
        (-18.462, 0.5, None),
        (9.505, 3.45, 1.61272),  # 10
        (-10.051, 0.5, 1.74077),
        (4.905, 3.42, None),
        (15.706, 1.01, 1.60342),
        (17250.422, d14, None),
        (11.303, 1.78, 1.56384),  # 15
        (-48.249, 3.94, None),  # 16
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

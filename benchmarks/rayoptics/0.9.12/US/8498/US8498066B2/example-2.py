"""Projection zoom lens, 9 elements, 16 to 25.62 mm, f/2.55 to 3.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.8  # no value depends on it

POSITIONS = {  # d8, d19
    1: (19.86, 22.74),
    2: (2.8, 31.38),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (1.874858, -5.87979e-05, 9.991033e-07, -7.624939e-09, 3.003012e-10),
    19: (-0.69899, 3.56641e-05, 1.114679e-06, -1.627e-08, 4.699e-10),
}  # fmt: skip


def rows(d8, d19):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (63.28, 5.13, 1.487),  # 1
        (496.35, 0.1, None),
        (47.84, 3.4, 1.729),
        (18.22, 6.26, None),
        (201.36, 1.4, 1.74),  # 5
        (21.14, 10.62, None),
        (28.59, 3.09, 1.85),
        (40.98, d8, None),
        (35.99, 3.67, 1.496),
        (-259.59, 0.1, None),  # 10
        (18.56, 5.5, 1.67),
        (-536.96, 0.3, None),
        (365.99, 4.8, 1.728),
        (28.1, 1.39, None),
        (0.0, 2.57, None),  # 15
        (-21.93, 1.4, 1.728),
        (41.8, 0.26, None),
        (24.14, 4.06, 1.69036),
        (-20.313, d19, None),
        (0.0, 1.05, 1.511),  # 20
        (0.0, 1.11, None),  # 21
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
print(json.dumps(out))

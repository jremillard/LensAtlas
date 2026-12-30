"""Zoom projection lens, 10 elements, 15.05 to 22.28 mm, f/1.95 to 2.54. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.75  # no value depends on it

POSITIONS = {  # d4, d6, d9, d12, d17, d22
    1: (28.08, 49.55, 12.13, 2.73, 3.06, 12.85739),
    2: (19.03, 28.47, 23.55, 5.85, 18.64, 12.85747),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 2.403e-05, -1.119e-07, 3.418e-10, -5.654e-13, 3.833e-16),
    2: (0.0, 1.995e-05, -1.267e-07, 1.463e-10, 5.385e-13, -2.316e-15),
}  # fmt: skip


def rows(d4, d6, d9, d12, d17, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (80.64, 3.0, 1.58313),  # 1
        (19.13, 11.32, None),
        (-58.24, 1.5, 1.48749),
        (39.97, d4, None),
        (161.59, 4.24, 1.834),  # 5
        (-89.08, d6, None),
        (39.24, 3.41, 1.57099),
        (-1224.13, 3.65, None),
        (0.0, d9, None),
        (222.14, 1.0, 1.834),  # 10
        (18.81, 5.64, 1.48749),
        (-35.48, d12, None),
        (-18.89, 1.2, 1.834),
        (56.11, 5.11, 1.48749),
        (-27.83, 0.15, None),  # 15
        (104.58, 6.79, 1.48749),
        (-24.37, d17, None),
        (366.06, 2.69, 1.78472),
        (-75.93, 2.0, None),
        (0.0, 23.61, 1.51633),  # 20
        (0.0, 18.0, 1.80518),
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
print(json.dumps(out))

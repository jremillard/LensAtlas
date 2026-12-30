"""Zoom lens, 13 elements, 29.093 to 82.06 mm, f/4 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d21, d26
    1: (47.186, 0.597, 37.187996),
    2: (13.109, 6.717, 48.527107),
    3: (0.749, 12.597, 59.407337),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 3.509e-06, 4.73e-10, 9.252e-12, 1.432e-14),
}  # fmt: skip


def rows(d10, d21, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (51.307, 1.9, 1.804),  # 1
        (23.226, 6.0, None),
        (64.19, 3.0, 1.49171),
        (70.028, 2.01, None),
        (484.49, 1.6, 1.883),  # 5
        (36.175, 2.57, None),
        (76.671, 2.06, 1.78472),
        (145.509, 0.12, None),
        (35.639, 3.72, 1.80518),
        (86.222, d10, None),  # 10
        (34.524, 4.26, 1.804),
        (258.192, 1.5, None),
        (0.0, 0.5, None),
        (28.971, 2.56, 1.6968),
        (43.847, 0.13, None),  # 15
        (21.927, 2.97, 1.61765),
        (47.977, 1.26, None),
        (271.483, 3.1, 1.84666),
        (16.911, 2.15, None),
        (56.218, 3.83, 1.7859),  # 20
        (-58.375, d21, None),
        (-336.346, 3.79, 1.5927),
        (-41.945, 3.69, 1.83481),
        (39.767, 1.11, None),
        (51.795, 4.36, 1.5927),  # 25
        (-70.554, d26, None),  # 26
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

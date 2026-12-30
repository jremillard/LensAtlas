"""Zoom lens, 8 elements, 4.8 to 16.8 mm, f/2.8 to 4.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.24  # no value depends on it

POSITIONS = {  # d4, d8, d11, d17
    1: (1.56985, 11.96776, 9.36708, 1.0),
    2: (9.09074, 4.44687, 6.84144, 3.52565),
    3: (11.53549, 2.00212, 1.5, 8.86708),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -0.00032539, -1.2741e-05, -1.7372e-07),
    12: (0.0, -0.00030986, -4.4168e-07, -7.4818e-08),
}  # fmt: skip


def rows(d4, d8, d11, d17):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (24.6646, 1.0, 1.80518),  # 1
        (21.7287, 1.0, None),
        (35.2428, 4.0, 1.51633),
        (-57.7414, d4, None),
        (-127.544, 1.0, 1.7725),  # 5
        (4.9939, 2.5618, None),
        (22.841, 2.3, 1.84666),
        (266.9477, d8, None),
        (0.0, 1.0, None),
        (8.9364, 1.3, 1.51633),  # 10
        (8.7258, d11, None),
        (7.4998, 3.8883, 1.6779),
        (-72.9268, 0.2756, None),
        (22.2557, 1.0, 1.84666),
        (6.7138, 0.8471, None),  # 15
        (20.129, 2.2, 1.7725),
        (-19.126, d17, None),
        (0.0, 4.0, 1.51633),
        (0.0, 1.0, None),
        (0.0, 2.1, 1.51633),  # 20
        (0.0, 4.22, 1.617),
        (0.0, 1.0, None),
        (0.0, 0.8, 1.51633),
        (0.0, 1.1996, None),  # 24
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

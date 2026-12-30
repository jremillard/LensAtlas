"""Zoom lens, 7 elements, 3.7 to 11 mm, f/2.8 to 4.72. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.19  # no value depends on it

POSITIONS = {  # d4, d11, d15
    1: (11.539, 3.643, 1.218189),
    2: (4.782, 6.446, 1.59762),
    3: (1.5, 12.546, 0.967491),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.83638, 0.0010888, 2.2967e-05, 7.7583e-07, -1.4352e-08, 0.0),
    6: (0.1149, -0.00093987, 2.3171e-05, -1.9816e-05, 2.3207e-06, 0.0),
    11: (-27.231, 0.00037264, 7.0165e-05, -2.0813e-06, -1.8058e-06, 1.9225e-07),
}  # fmt: skip


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (18.622, 0.8, 1.8042),  # 1
        (3.415, 1.446, None),
        (5.592, 1.65193, 1.84666),
        (9.598, d4, None),
        (0.0, 0.1, None),  # 5
        (6.033, 1.344, 1.80518),
        (3.937, 1.768, 1.8042),
        (-4.807, 0.8, 1.5927),
        (4.664, 0.986, None),
        (11.144, 1.017, 1.58913),  # 10
        (-33.891, d11, None),
        (8.711, 1.248, 1.618),
        (89.713, 0.7577, None),
        (0.0, 1.7, 1.5168),
        (0.0, d15, None),  # 15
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

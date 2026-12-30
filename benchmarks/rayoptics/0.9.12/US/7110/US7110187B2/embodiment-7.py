"""Zoom lens, 7 elements, 6.12 to 29.4 mm, f/2.57 to 6.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d12, d14, d18
    1: (25.93, 4.23, 1.55, 1.002032),
    2: (5.98, 12.53, 4.04, 1.006864),
    3: (1.0, 28.27, 4.79, 1.006237),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.21, -0.0002446, -1.3274e-07, -8.1816e-08, 3.3658e-10),
    6: (-14.9562, 0.00058396, -3.6513e-05, 1.3443e-06, -5.2218e-08),
    7: (-0.1019, -0.00020316, -8.9653e-06, 3.2982e-07, -2.9683e-08),
    13: (0.0, -0.00069496, 4.8793e-05, -1.2248e-06, 1.9803e-08),
    14: (0.0, -0.0010925, 7.4952e-05, -1.9895e-06, 3.1831e-08),
}  # fmt: skip


def rows(d4, d12, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-69.8941, 1.3, 1.8061),  # 1
        (7.269, 2.5479, None),
        (15.1334, 2.3332, 1.84666),
        (96.7893, d4, None),
        (0.0, 0.8, None),  # 5
        (13.2514, 2.1225, 1.58913),
        (-31.862, 0.3846, None),
        (8.126, 3.5, 1.6779),
        (-28.9813, 2.0, 1.90366),
        (5.3172, 1.2001, None),  # 10
        (14.3446, 2.6, 1.72),
        (151.6777, d12, None),
        (10.845, 2.0893, 1.497),
        (32.1577, d14, None),
        (0.0, 0.95, 1.54771),  # 15
        (0.0, 0.6, None),
        (0.0, 0.5, 1.51633),
        (0.0, d18, None),  # 18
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

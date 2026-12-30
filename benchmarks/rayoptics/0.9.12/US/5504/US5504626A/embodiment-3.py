"""Zoom lens, 11 elements, 29 to 106.1 mm, f/4.6 to 5.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d8, d13, d17, d21
    1: (20.8091, 27.5201, 2.8, 17.4191, 38.562635),
    2: (5.0, 12.0175, 6.6581, 9.737, 58.13158),
    3: (1.3, 1.0642, 11.898, 1.8, 91.077401),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    19: (0.0, 1.7504e-05, 5.8015e-08, -3.6949e-10, 5.6249e-12, -3.1232e-14),
}  # fmt: skip


def rows(d6, d8, d13, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (139.516, 2.2, 1.7432),  # 1
        (27.299, 6.86, None),
        (-778.448, 1.85, 1.757),
        (45.37, 0.15, None),
        (36.008, 4.5, 1.84666),  # 5
        (126.296, d6, None),
        (96.76, 1.9, 1.48749),
        (55.209, d8, None),
        (45.96, 1.5, 1.84666),
        (21.64, 6.55, 1.713),  # 10
        (-86.478, 0.15, None),
        (24.608, 4.7, 1.48749),
        (519.023, d13, None),
        (0.0, 1.1, None),
        (-101.0, 3.5, 1.80518),  # 15
        (-17.756, 1.4, 1.762),
        (39.982, d17, None),
        (100.54, 4.0, 1.53746),
        (-35.8593, 0.15, None),
        (-66.5, 1.6, 1.80518),  # 20
        (0.0, d21, None),  # 21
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))

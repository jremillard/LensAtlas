"""Zoom lens, 9 elements, 39.14 to 105.77 mm, f/4.2 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d17
    1: (1.8, 16.85, 4.642736),
    2: (8.14, 8.76, 21.87122),
    3: (15.24, 2.38, 45.40776),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-0.4, -1.75e-05, -5.74e-08, -2.55e-09, -6.06e-12),
}  # fmt: skip


def rows(d4, d11, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (26.46, 1.2, 1.80518),  # 1
        (17.89, 0.5, None),
        (17.06, 4.0, 1.63854),
        (98.66, d4, None),
        (0.0, 2.1, None),  # 5
        (-17.48, 1.5, 1.717),
        (8.8, 7.86, 1.64769),
        (-23.57, 0.2, None),
        (31.87, 1.2, 1.84666),
        (13.28, 5.4, 1.58313),  # 10
        (-22.13, d11, None),
        (-31.89, 2.8, 1.84666),
        (-21.36, 0.2, None),
        (-27.64, 1.5, 1.72),
        (2438.66, 5.12, None),  # 15
        (-20.66, 1.8, 1.58913),
        (-132.61, d17, None),  # 17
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

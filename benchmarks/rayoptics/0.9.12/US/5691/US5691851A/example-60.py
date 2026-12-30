"""Zoom lens, 6 elements, 28.32 to 90.13 mm, f/3.61 to 9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6, d9, d11, d13
    1: (8.34, 3.65, 3.75, 0.88, 16.3, 6.482234),
    2: (4.27, 10.67, 7.05, 5.28, 4.47, 35.911518),
    3: (1.59, 0.82, 7.78, 7.36, 3.27, 62.717095),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.5012, -5.015e-07, 2.129e-08, 9.775e-13),
    4: (1.09, -1.301e-06, -2.099e-08, -3.339e-10),
    5: (0.006031, -1.005e-05, 1.109e-07, -2.227e-09),
    8: (6.733, 4.456e-06, 2.597e-07, 3.168e-08),
    11: (-1.15, -2.883e-05, -3.543e-08, 3.957e-10),
    12: (-0.2731, 1.062e-05, -1.954e-08, 2.997e-11),
}  # fmt: skip


def rows(d2, d4, d6, d9, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (102.6, 1.3, 1.49699),  # 1
        (31.0, d2, None),
        (220.75, 1.6, 1.48749),
        (46.13, d4, None),
        (11.73, 2.8, 1.51633),  # 5
        (127.74, d6, None),
        (0.0, 1.35, None),
        (-19.05, 2.8, 1.80518),
        (-73.28, d9, None),
        (956.98, 4.5, 1.77249),  # 10
        (-16.14, d11, None),
        (-15.53, 1.8, 1.63999),
        (-196.08, d13, None),  # 13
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

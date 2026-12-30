"""Projection zoom lens, 11 elements, 13.65 to 21.9 mm, f/1.48 to 1.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.68  # no value depends on it

POSITIONS = {  # d2, d7, d10, d12, d18
    1: (9.51, 15.66, 21.39, 3.74, 1.1),
    2: (10.38, 5.65, 11.74, 11.96, 11.36),
    3: (9.56, 1.0, 1.0, 18.06, 21.3),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, -2.1003e-05, -2.9904e-08, 8.2811e-11, -3.2507e-13, 1.3138e-16),
    11: (0.0, 2.9365e-07, 5.2679e-10, 0.0, 0.0, 0.0),
    16: (0.0, 2.2311e-05, 4.0812e-08, -1.5e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d7, d10, d12, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (54.358, 2.0, 1.6968),  # 1
        (19.236, d2, None),
        (280.371, 2.0, 1.51633),
        (32.791, 0.1, 1.5138),
        (25.8, 8.08, None),  # 5
        (611.83, 3.4, 1.84666),
        (-144.093, d7, None),
        (35.619, 1.5, 1.80518),
        (21.382, 5.5, 1.801),
        (146.171, d10, None),  # 10
        (39.527, 3.6, 1.7432),
        (93.672, d12, None),
        (0.0, 7.0, None),
        (-15.62, 1.2, 1.80518),
        (61.281, 4.0, 1.58642),  # 15
        (-33.694, 2.18, None),
        (-84.079, 6.4, 1.7432),
        (-20.156, d18, None),
        (46.235, 5.0, 1.6968),
        (-95.202, 5.75, None),  # 20
        (0.0, 25.75, 1.51633),
        (0.0, 3.0, None),  # 22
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

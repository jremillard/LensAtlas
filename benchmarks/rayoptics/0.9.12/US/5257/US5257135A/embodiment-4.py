"""Zoom lens, 6 elements, 36 to 102 mm, f/4.6 to 5.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d13
    1: (1.8, 24.914, 51.28129),
    2: (13.24, 12.024, 64.16958),
    3: (27.783, 1.5, 74.6917),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 6.0811e-06, 5.3548e-09, 4.6696e-12, 0.0, 0.0),
    5: (0.0, 5.5742e-05, -3.9986e-07, 2.4204e-09, -1.01e-11, 2.52e-14),
    7: (0.0, -8.1496e-05, 1.2724e-07, -1.651e-09, -2.34e-11, 4.95e-14),
    8: (0.0, -6.3147e-05, 3.8948e-08, -2.4566e-09, -1.6357e-12, 7.1514e-15),
    10: (0.0, -1.373e-05, 4.3733e-08, -1.6005e-09, 1.0247e-11, -2.8777e-14),
    12: (0.0, 6.3464e-05, -6.2425e-08, -9.4682e-10, 0.0, 0.0),
    13: (0.0, 0.0001194, 3.1156e-07, 2.8779e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d8, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-117.881, 2.5, 1.762),  # 1
        (40.885, 2.1, None),
        (34.061, 6.3, 1.6583),
        (-43.513, d4, None),
        (-39.46, 1.5, 1.7545),  # 5
        (18.195, 4.7, None),
        (50.487, 4.0, 1.7552),
        (-155.711, d8, None),
        (0.0, 2.5, None),
        (15.844, 6.5, 1.618),  # 10
        (-89.936, 5.45, None),
        (-38.14, 4.7, 1.84666),
        (156.985, d13, None),  # 13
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

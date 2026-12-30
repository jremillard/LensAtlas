"""Zoom lens, 16 elements, 7.337 to 74.694 mm, f/2.8 to 3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.37  # no value depends on it

POSITIONS = {  # d6, d15, d16, d21, d24, d29
    1: (1.0, 55.59662, 20.18772, 2.76426, 7.71856, 4.7056),
    2: (11.42124, 25.85692, 14.53075, 4.80624, 7.83389, 8.311),
    3: (30.94061, 13.75365, 11.35844, 7.15711, 6.0472, 10.7932),
    4: (48.29039, 6.56339, 7.51283, 10.16404, 4.97905, 8.56974),
    5: (59.3021, 2.5, 1.55935, 16.30729, 4.2744, 13.1442),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 8.8203e-06, 9.5199e-09, -4.6923e-11),
    17: (0.0, -1.2806e-05, -2.1296e-09, -2.5132e-11),
    25: (0.0, -1.7844e-05, 8.4598e-10, 1.307e-10),
}  # fmt: skip


def rows(d6, d15, d16, d21, d24, d29):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (117.1093, 2.6, 1.84666),  # 1
        (78.9815, 0.29, None),
        (83.6308, 7.136, 1.497),
        (81360.0, 0.2, None),
        (64.0026, 7.2854, 1.497),  # 5
        (406.9074, d6, None),
        (173.0596, 1.5, 1.7725),
        (14.7807, 8.6963, None),
        (-33.4479, 1.3643, 1.7725),
        (82.7642, 1.5769, None),  # 10
        (-78.1187, 0.4088, 1.6668),
        (518.9177, 1.2, 1.6935),
        (55.8817, 0.0065, None),
        (43.142, 5.9081, 1.68893),
        (-31.805, d15, None),  # 15
        (0.0, d16, None),
        (21.9025, 3.3063, 1.497),
        (-1082000.0, 0.2991, None),
        (30.2359, 1.1208, 1.7725),
        (14.9061, 5.0481, 1.497),  # 20
        (-81.9434, d21, None),
        (-101.203, 0.9, 1.51633),
        (15.4168, 1.8234, 1.84666),
        (20.2251, d24, None),
        (42.965, 4.1635, 1.497),  # 25
        (-21.2353, 0.15, None),
        (-231.8094, 2.6973, 1.497),
        (-16.2244, 1.2276, 1.84666),
        (-47.08, d29, None),
        (0.0, 16.0, 1.51633),  # 30
        (0.0, 1.0, None),
        (0.0, 2.6, 1.54771),
        (0.0, 1.0, None),
        (0.0, 0.75, 1.51633),
        (0.0, 1.24, None),  # 35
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))

"""Zoom lens, 9 elements, 3.65 to 29.2 mm, f/1.8 to 2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.18  # no value depends on it

POSITIONS = {  # d5, d10, d11, d15, d17, d21
    1: (0.5, 14.282, 6.67, 1.579, 1.864, 0.999824),
    2: (9.276, 5.506, 5.155, 1.177, 3.78, 1.00045),
    3: (13.782, 1.0, 1.0, 2.339, 6.773, 1.000555),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -0.00027972, 4.2085e-06, -3.7506e-07),
    12: (0.0, -0.00062959, -8.9037e-06, 1.1052e-08),
    13: (0.0, 0.00082473, -1.4364e-05, 8.2645e-07),
}  # fmt: skip


def rows(d5, d10, d11, d15, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (32.2988, 1.0, 1.84666),  # 1
        (20.4603, 4.0845, 1.60311),
        (6546.0829, 0.15, None),
        (18.8069, 2.4325, 1.56384),
        (52.0984, d5, None),  # 5
        (52.4371, 0.7, 1.7725),
        (4.8877, 3.3502, None),
        (-24.3828, 0.7, 1.48749),
        (8.9707, 2.1, 1.80518),
        (29.1234, d10, None),  # 10
        (0.0, d11, None),
        (5.591, 3.5, 1.6691),
        (-12.4801, 0.15, None),
        (34.8847, 0.7464, 1.80518),
        (5.0104, d15, None),  # 15
        (10.3129, 1.7, 1.56384),
        (-39.148, d17, None),
        (0.0, 4.5, 1.51633),
        (0.0, 1.0, None),
        (0.0, 1.0, 1.48749),  # 20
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

"""Zoom lens, 8 elements, 4.8 to 14.4 mm, f/2.8 to 4.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.24  # no value depends on it

POSITIONS = {  # d2, d7, d10, d16
    1: (1.63036, 13.38732, 7.99812, 1.05392),
    2: (9.60336, 5.41432, 5.58274, 3.4693),
    3: (13.01556, 2.00212, 1.5, 7.55204),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, -0.00025367, -7.5684e-06, -7.1059e-08),
    11: (0.0, -0.00050319, 1.6332e-06, -2.474e-07),
}  # fmt: skip


def rows(d2, d7, d10, d16):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (73.704, 2.2, 1.60311),  # 1
        (-251.3948, d2, None),
        (31.4537, 1.0, 1.7725),
        (5.9703, 2.5649, None),
        (14.8321, 1.0, 1.48749),  # 5
        (8.1922, 2.8, 1.80518),
        (11.8606, d7, None),
        (0.0, 1.0, None),
        (11.183, 1.5, 1.51633),
        (14.3638, d10, None),  # 10
        (6.6376, 3.5452, 1.6779),
        (-53.0828, 0.1065, None),
        (15.6088, 1.0, 1.84666),
        (5.6915, 1.1262, None),
        (20.2174, 2.2, 1.71999),  # 15
        (-22.7437, d16, None),
        (0.0, 2.1, 1.51633),
        (0.0, 4.22, 1.617),
        (0.0, 1.0, None),
        (0.0, 0.8, 1.51633),  # 20
        (0.0, 2.4595, None),  # 21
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

"""Zoom lens, 14 elements, 28.84 to 101.49 mm, f/3.8 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d20, d26
    1: (7.17, 2.6, 11.94, 6.959875),
    2: (2.94, 12.69, 5.96, 22.53507),
    3: (0.49, 23.55, 0.8, 48.98568),
}

ASPHERES = {  # surface: K, A4, A6, A8
    20: (-0.2834, 1.509e-05, -2.356e-08, -1.656e-09),
}  # fmt: skip


def rows(d6, d11, d20, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (-89.96, 1.3, 1.7725),  # 1
        (31.72, 1.19, None),
        (56.05, 1.2, 1.713),
        (28.28, 0.88, None),
        (27.97, 2.6, 1.80518),  # 5
        (115.76, d6, None),
        (32.45, 0.9, 1.84666),
        (17.7, 2.5, 1.48749),
        (97.69, 0.3, None),
        (30.58, 2.8, 1.618),  # 10
        (-50.59, d11, None),
        (-17.19, 0.87, 1.64769),
        (-65.18, 1.1, None),
        (0.0, 0.7, None),
        (-135.55, 0.8, 1.48749),  # 15
        (29.17, 2.68, 1.84666),
        (-46.54, 3.52, None),
        (43.19, 1.1, 1.84666),
        (12.16, 5.6, 1.58313),
        (-22.08, d20, None),  # 20
        (-44.97, 3.6, 1.84666),
        (-19.71, 0.15, None),
        (-22.98, 1.3, 1.804),
        (-243.3, 3.51, None),
        (-21.35, 1.5, 1.788),  # 25
        (-707.09, d26, None),  # 26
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

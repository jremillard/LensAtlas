"""Zoom lens, 6 elements, 5.92 to 11.84 mm, f/2.83 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d12, d14, d16
    1: (5.75, 3.51, 1.0, 0.595488),
    2: (3.85, 1.68, 4.72, 0.607806),
    3: (0.48, 0.48, 9.3, 0.58231),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-268.908, -0.000387119, 0.000106059, -1.02065e-05, 4.31045e-07),
    7: (-755840.0, -0.00318389, -0.000119637, -4.73134e-05, 1.19132e-05),
    12: (0.0838632, 0.00168911, -0.000304922, -1.10847e-05, 8.92638e-06),
    14: (1.89274, -0.00363853, 0.000134005, -1.45233e-05, -5.43804e-06),
}  # fmt: skip


def rows(d5, d12, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (13.901, 0.8, 1.696797),  # 1
        (6.887, 2.5, None),
        (0.0, 8.5, 1.49171),
        (0.0, 1.0, 1.49171),
        (-47.696, d5, None),  # 5
        (0.0, 0.7, None),
        (390.05, 1.7, 1.49171),
        (-4.718, 0.15, None),
        (13.728, 3.0, 1.84666),
        (6.445, 0.2, None),  # 10
        (-28.965, 1.8, 1.49171),
        (-3.873, d12, None),
        (62.333, 0.8, 1.58306),
        (4.834, d14, None),
        (0.0, 0.6, 1.51633),  # 15
        (0.0, d16, None),  # 16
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

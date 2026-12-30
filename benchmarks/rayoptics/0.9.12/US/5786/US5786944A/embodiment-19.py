"""Zoom lens, 8 elements, 82 to 158 mm, f/4.6 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12, d16
    1: (5.128, 18.936, 29.822033),
    2: (16.319, 7.745, 54.088358),
    3: (21.887, 1.0, 78.668435),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    12: (0.0, 4.1519e-06, -1.9986e-09, -2.7913e-11, -1.1359e-13, 1.4355e-15),
    13: (0.0, 2.2402e-06, 1.4821e-08, 1.2811e-11, -2.6781e-14, -2.003e-15),
    16: (0.0, -3.2367e-06, -1.9044e-08, 1.4468e-10, 4.526e-12, -4.2698e-14),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (29.774, 4.9, 1.691),  # 1
        (-734.214, 0.9, None),
        (1135.048, 1.0, 1.80518),
        (61.587, d4, None),
        (0.0, 2.0, None),  # 5
        (-19.512, 1.0, 1.48749),
        (-99.455, 2.5, None),
        (-26.84, 2.4, 1.67339),
        (-18.643, 4.5, None),
        (67.466, 4.1, 1.51728),  # 10
        (-20.737, 0.81, 1.75),
        (-36.181, d12, None),
        (-28.411, 1.8, 1.8335),
        (-20.858, 0.4, None),
        (-19.368, 0.8, 1.7545),  # 15
        (-136.49, d16, None),  # 16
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

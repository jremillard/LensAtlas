"""Viewfinder, 8 elements, angular magnification 0.373 to 1.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12
    1: (24.2, 24.06),
    2: (12.14, 58.38),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -0.000719, 2.723e-05, -2.018e-06, 5.503e-08),
    15: (0.0, -0.0001049, 4.284e-06, -3.069e-08, -2.786e-09),
}  # fmt: skip


def rows(d6, d12):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-100.0, 3.5, 1.50137),  # 1
        (-10.55, 0.5, None),
        (16.53, 4.0, 1.50137),
        (-11.23, 13.0, None),
        (10.55, 3.5, 1.50137),  # 5
        (100.0, d6, None),
        (8.85, 4.5, 1.49171),
        (-10.95, 2.5, None),
        (-56.59, 2.0, 1.80518),
        (8.8, 3.3, None),  # 10
        (3279.75, 3.5, 1.49171),
        (-9.99, d12, None),
        (18.34, 3.0, 1.49171),
        (0.0, 28.8, None),
        (30.07, 3.5, 1.49171),  # 15
        (-32.15, 16.0, None),
        (0.0, 0.0, None),  # 17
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
print(json.dumps(out))

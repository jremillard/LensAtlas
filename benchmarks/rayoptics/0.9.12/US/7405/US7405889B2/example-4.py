"""Zoom lens, 5 elements, 5.923 to 11.492 mm, f/3.61 to 5.09. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (6.09, 7.1, 1.22),
    2: (3.53, 8.99, 1.21),
    3: (1.3, 12.17, 1.18),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.13, 0.00183732, -2.30469e-05, 4.01044e-06, -1.91354e-07),
    6: (-0.345, -5.9887e-05, 6.13929e-06, -2.9642e-06, 8e-07),
    9: (0.0, 0.0041618, 9.375e-05, 6.17499e-05, 1.48794e-07),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (76.65, 1.2, 1.8061),  # 1
        (3.276, 1.4, None),
        (6.251, 1.7, 1.84666),
        (16.782, d4, None),
        (0.0, -0.2, None),  # 5
        (4.384, 2.3, 1.6935),
        (300.0, 0.8, 1.84666),
        (6.297, 2.4, 1.48749),
        (-13.015, d9, None),
        (0.0, 1.3, 1.51633),  # 10
        (0.0, d11, None),  # 11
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

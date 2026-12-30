"""Zoom lens for video cameras, 13 elements, 1 to 7.81 mm, f/2.85 to 2.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d12, d20, d27
    1: (0.16, 3.18, 1.02, 1.328413),
    2: (2.42, 0.91, 0.35, 2.007536),
    3: (3.06, 0.28, 0.69, 1.665898),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (-5.57572, 0.015201, -0.00661741, 0.00822409, -0.0132171),
    25: (-3.03297, 0.0, 0.0194316, -0.00823349, 0.0),
}  # fmt: skip


def rows(d5, d12, d20, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (6.269, 0.24, 1.84666),  # 1
        (3.967, 1.05, 1.496999),
        (-106.696, 0.03, None),
        (3.797, 0.6, 1.696797),
        (12.202, d5, None),  # 5
        (10.149, 0.14, 1.804),
        (0.995, 0.56, None),
        (-3.724, 0.12, 1.696797),
        (4.36, 0.09, None),
        (1.916, 0.37, 1.84666),  # 10
        (-26.443, 0.11, 1.772499),
        (3.515, d12, None),
        (0.0, 0.26, None),
        (2.87, 0.34, 1.583126),
        (22.034, 0.17, None),  # 15
        (4.725, 0.12, 1.84666),
        (3.25, 0.09, None),
        (12.489, 0.26, 1.48749),
        (-4.205, 0.25, None),
        (0.0, d20, None),  # 20
        (4.536, 0.38, 1.48749),
        (-2.055, 0.1, 1.84666),
        (-5.112, 0.1, None),
        (-63.454, 0.31, 1.583126),
        (-2.873, 0.71, None),  # 25
        (0.0, 0.69, 1.51633),
        (0.0, d27, None),  # 27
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

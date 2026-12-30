"""Zoom lens, 15 elements, 1 to 11.79 mm, f/1.65 to 2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d22, d32
    1: (0.17, 4.88, 1.98, 1.029803),
    2: (3.71, 1.35, 1.14, 1.864727),
    3: (4.7, 0.35, 1.89, 1.123571),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (0.496648, 0.000580929, 6.64646e-05, 0.0),
    19: (14.0724, 0.0054961, 0.00030833, 0.000336288),
    23: (-0.476698, -0.00261764, 0.00013279, -4.95738e-06),
}  # fmt: skip


def rows(d5, d13, d22, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (10.374, 0.32, 1.84666),  # 1
        (5.695, 1.27, 1.603112),
        (-180.598, 0.04, None),
        (5.778, 0.78, 1.696797),
        (19.516, d5, None),  # 5
        (8.548, 0.19, 1.882997),
        (1.552, 0.7, None),
        (-3.274, 0.14, 1.834807),
        (-29.337, 0.11, None),
        (2.61, 0.58, 1.84666),  # 10
        (-5.401, 0.05, None),
        (-3.527, 0.14, 1.772499),
        (3.752, d13, None),
        (0.0, 0.71, None),
        (-3.173, 0.28, 1.6779),  # 15
        (-6.447, 0.44, None),
        (9.216, 0.16, 1.846659),
        (5.554, 0.64, 1.6779),
        (-7.524, 0.35, None),
        (-61.514, 0.16, 1.603112),  # 20
        (3.578, 0.47, 1.60342),
        (-329.776, d22, None),
        (4.655, 0.64, 1.583126),
        (-12.477, 0.04, None),
        (5.495, 0.19, 1.84666),  # 25
        (2.569, 1.04, 1.48749),
        (-7.822, 0.47, None),
        (0.0, 0.33, 1.51633),
        (0.0, 0.33, 1.55232),
        (0.0, 0.18, 1.55671),  # 30
        (0.0, 3.29, 1.58913),
        (0.0, d32, None),  # 32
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

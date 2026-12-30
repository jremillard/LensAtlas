"""Zoom lens, 8 elements, 4.33 to 10.28 mm, f/2.7 to 4.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.22  # no value depends on it

POSITIONS = {  # d6, d13, d15, d17
    1: (11.84, 1.66, 3.306, 0.9998407),
    2: (5.63, 5.16, 3.072, 0.9998803),
    3: (1.53, 10.57, 2.665, 0.999552),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    4: (0.0, -0.0011834, -5.15513e-05, 2.55275e-06, -2.44284e-07, -3.45686e-09, 1.00396e-09, -4.09624e-11, 2.60442e-13),
    8: (0.0, -0.000206641, -6.64406e-06, 1.79604e-06, -1.275e-07, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, 0.00100672, 5.7766e-05, -1.3511e-06, 4.73799e-07, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, -0.000240787, 3.74286e-05, -3.77197e-06, 1.38975e-07, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (26.338, 1.0, 1.7725),  # 1
        (5.957, 1.15, None),
        (11.354, 1.0, 1.7433),
        (4.8, 1.68, None),
        (9.326, 1.89, 1.74077),  # 5
        (76.543, d6, None),
        (0.0, 1.0, None),
        (5.24, 2.97, 1.72342),
        (-17.637, 0.2, None),
        (-11.727, 0.81, 1.80518),  # 10
        (5.109, 0.17, None),
        (6.368, 2.5, 1.5168),
        (-10.112, d13, None),
        (13.474, 1.6, 1.48749),
        (164.596, d15, None),  # 15
        (0.0, 3.25, 1.5168),
        (0.0, d17, None),  # 17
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

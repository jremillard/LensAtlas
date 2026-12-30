"""Zoom lens, 7 elements, 7.73 to 19.65 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.39  # no value depends on it

POSITIONS = {  # d4, d6, d8, d20
    1: (0.763, 0.973, 9.264, 0.9998182),
    2: (5.477, 1.915, 3.608, 0.9998137),
    3: (9.277, 0.973, 0.75, 0.9997836),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -0.00023998, -2.9906e-05, 4.1548e-07),
    10: (0.0, -0.00076945, 5.9072e-05, -1.1708e-05),
    15: (0.0, 0.0014822, 0.00020025, -1.2005e-06),
}  # fmt: skip


def rows(d4, d6, d8, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (17.7946, 1.4097, 1.84666),  # 1
        (11.653, 0.1743, None),
        (11.8216, 3.4004, 1.6968),
        (-245.1207, d4, None),
        (-22.2084, 1.0, 1.6968),  # 5
        (5.8519, d6, None),
        (7.5964, 1.4, 1.84666),
        (11.0167, d8, None),
        (0.0, 0.8, None),
        (4.5276, 2.3284, 1.72),  # 10
        (45.3703, 1.2323, None),
        (24.9582, 0.8, 1.80518),
        (3.6293, 1.04, None),
        (4.5482, 2.1063, 1.6935),
        (115.0989, 1.9839, None),  # 15
        (0.0, 1.2, 1.51633),
        (0.0, 3.3, 1.54771),
        (0.0, 0.375, None),
        (0.0, 0.45, 1.51633),
        (0.0, d20, None),  # 20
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

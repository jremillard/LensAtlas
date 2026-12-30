"""Zoom lens, 9 elements, 5.4 to 16 mm, f/2.5 to 4.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.27  # no value depends on it

POSITIONS = {  # d8, d16, d20
    1: (20.857, 2.505, 0.001248),
    2: (6.792, 7.205, 0.004646),
    3: (2.222, 11.731, 0.008702),
}

ASPHERES = {  # surface: K, A4, A6
    15: (0.0, -0.000817, -6.24e-05),
    17: (0.0, 4.46e-05, 1.99e-06),
}  # fmt: skip


def rows(d8, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (55.142, 2.54, 1.58913),  # 1
        (-133.765, 0.2, None),
        (34.341, 1.13, 1.83481),
        (10.711, 2.13, None),
        (161.643, 1.0, 1.804),  # 5
        (8.99, 1.92, None),
        (11.654, 2.08, 1.80518),
        (39.607, d8, None),
        (0.0, 0.7, None),
        (13.234, 1.36, 1.6968),  # 10
        (-212.728, 0.2, None),
        (6.231, 1.96, 1.58913),
        (41.951, 3.03, 1.80518),
        (4.989, 0.49, None),
        (14.131, 1.55, 1.58913),  # 15
        (-250.752, d16, None),
        (29.549, 1.73, 1.6935),
        (-71.959, 3.442, None),
        (0.0, 1.8, 1.51633),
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

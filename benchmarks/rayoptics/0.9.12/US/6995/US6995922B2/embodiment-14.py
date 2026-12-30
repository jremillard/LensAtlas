"""Zoom lens, 9 elements, 4.6054 to 11.8989 mm, f/2.8829 to 4.4948. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d8, d9, d14, d16, d20
    1: (0.99784, 6.19915, 5.72406, 1.23607, 1.19738, 0.89973),
    2: (3.64375, 3.55363, 3.31931, 3.63698, 1.20041, 0.89967),
    3: (6.29756, 0.89936, 0.99818, 5.9601, 1.19936, 0.89973),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.002296, -4.0755e-05, 8.4958e-07),
    3: (0.0, -0.00097715, 7.4325e-06, -8.0802e-08),
    5: (0.0, -0.00098384, 0.00010716, -5.0787e-06),
    6: (0.0, -0.00172, 0.00015306, -1.1671e-05),
    10: (0.0, -0.00082826, -2.0132e-05, -2.8436e-06),
    11: (0.0, 0.00028435, -3.2184e-05, -1.5285e-07),
    17: (0.0, 0.00016601, -1.5929e-05, -1.2658e-06),
}  # fmt: skip


def rows(d4, d8, d9, d14, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (-6.3126, 7.2, 1.84666),  # 1
        (0.0, 0.15, None),
        (7.9075, 2.4, 1.8061),
        (-32.3622, d4, None),
        (-16.8551, 0.8, 1.7432),  # 5
        (5.1593, 0.6, None),
        (6.9778, 1.4, 1.84666),
        (22.3055, d8, None),
        (0.0, d9, None),
        (9.0856, 5.2004, 1.6935),  # 10
        (-7.1858, 0.15, None),
        (13.5232, 2.7985, 1.51742),
        (-7.1597, 0.7, 1.84666),
        (4.5074, d14, None),
        (6.5896, 2.1, 1.48749),  # 15
        (58.8701, d16, None),
        (11.5451, 1.6, 1.58423),
        (0.0, 0.7, None),
        (0.0, 0.6, 1.51633),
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

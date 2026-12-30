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
    1: (20.272, 2.007, 0.000141),
    2: (6.56, 6.798, 0.000566),
    3: (2.104, 11.412, 0.000398),
}

ASPHERES = {  # surface: K, A4, A6
    15: (0.0, -0.000838, -5.35e-05),
    17: (0.0, 2.82e-05, 1.93e-06),
}  # fmt: skip


def rows(d8, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (32.915, 2.9, 1.6228),  # 1
        (-257.587, 0.2, None),
        (42.395, 1.0, 1.83481),
        (10.364, 2.28, None),
        (0.0, 1.0, 1.804),  # 5
        (9.037, 1.88, None),
        (11.861, 2.08, 1.80518),
        (44.717, d8, None),
        (0.0, 0.7, None),
        (11.942, 1.38, 1.6968),  # 10
        (710.645, 0.32, None),
        (6.241, 2.03, 1.58913),
        (39.815, 2.5, 1.80518),
        (5.208, 0.73, None),
        (14.574, 1.71, 1.58913),  # 15
        (-182.342, d16, None),
        (30.371, 2.1, 1.58913),
        (-73.259, 3.738, None),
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

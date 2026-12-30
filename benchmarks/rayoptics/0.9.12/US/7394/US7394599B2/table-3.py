"""Zoom projection lens, 15 elements, 15.91 to 30.85 mm, f/2.29 to 3.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d2, d13, d25, d29
    1: (1.13, 25.55, 34.0, 0.4928903),
    2: (5.07, 9.31, 46.32, 0.5145449),
    3: (1.04, 1.07, 58.58, 0.5004643),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-85.9147, 5.94999e-05, -2.11612e-07, 1.80474e-09, -9.42222e-12, 2.91574e-14),
    22: (0.0, 9.66274e-06, -4.61666e-08, -3.29126e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d13, d25, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (232.431, 2.5, 1.5168),  # 1
        (-200.84, d2, None),
        (87.738, 2.0, 1.7433),
        (13.565, 5.5, None),
        (-31.648, 2.0, 1.8042),  # 5
        (15.063, 5.68, 1.8061),
        (-39.456, 2.36, None),
        (-12.873, 2.65, 1.713),
        (-23.58, 0.2, None),
        (241.77, 3.72, 1.8061),  # 10
        (-30.378, 0.7, None),
        (-23.363, 1.8, 1.71736),
        (-45.27, d13, None),
        (37.327, 4.9, 1.497),
        (-62.8, 0.2, None),  # 15
        (26.544, 4.08, 1.497),
        (949.899, 3.01, None),
        (-50.568, 1.0, 1.7725),
        (14.59, 5.53, 1.51742),
        (73.098, 2.27, None),  # 20
        (31.776, 5.6, 1.6935),
        (-42.607, 1.5, None),
        (-160.191, 1.35, 1.835),
        (17.544, 10.0, 1.48749),
        (-24.693, d25, None),  # 25
        (-100.0, 3.0, 1.7725),
        (-44.0, 0.63, None),
        (0.0, 3.0, 1.48745),
        (0.0, d29, None),  # 29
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

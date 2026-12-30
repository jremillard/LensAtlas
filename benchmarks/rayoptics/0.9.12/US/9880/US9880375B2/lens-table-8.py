"""Zoom lens, 10 elements, 3.1 to 7.99 mm, f/1.4 to 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.15  # no value depends on it

POSITIONS = {  # d7, d8, d19
    1: (15.17, 6.39, 0.78),
    2: (5.61, 3.27, 3.06),
    3: (0.5, 0.5, 6.81),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -0.00028096, -3.6695e-06, 8.96363e-08, -2.69984e-09),
    19: (0.0, 0.000276278, 2.921e-06, -1.92687e-07, 2.24851e-09),
}  # fmt: skip


def rows(d7, d8, d19):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (19.787, 0.85, 1.83481),  # 1
        (7.075, 3.9, None),
        (101.316, 0.8, 1.497),
        (11.085, 2.73, None),
        (-16.593, 0.8, 1.43875),  # 5
        (11.665, 5.5, 1.72047),
        (-84.315, d7, None),
        (0.0, d8, None),
        (19.529, 3.0, 1.497),
        (-19.282, 0.29, None),  # 10
        (13.67, 3.5, 1.497),
        (-15.993, 0.15, None),
        (-85.322, 0.8, 1.757),
        (8.086, 0.5, None),
        (9.26, 3.5, 1.59522),  # 15
        (-10.361, 0.15, None),
        (-15.147, 1.0, 1.6134),
        (4.8141616, 4.7, 1.59522),
        (-59.23464, d19, None),
        (0.0, 2.0, 1.51633),  # 20
        (0.0, 3.0, None),
        (0.0, 0.5, None),  # 22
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

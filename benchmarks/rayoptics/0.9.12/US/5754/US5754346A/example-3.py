"""Zoom lens, 11 elements, 1 to 14.88 mm, f/1.85 to 2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d17, d24
    1: (0.17, 5.37, 2.54, 0.947024),
    2: (3.76, 0.76, 1.31, 3.199557),
    3: (5.3, 0.25, 2.2, 1.279197),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (8.59691e-09, -0.0029985, -0.000131562, -6.55204e-05, 3.93268e-05),
}  # fmt: skip


def rows(d6, d12, d17, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (14.039, 0.26, 1.84666),  # 1
        (6.203, 0.31, None),
        (10.67, 0.72, 1.6968),
        (-193.059, 0.04, None),
        (5.18, 1.02, 1.6968),  # 5
        (138.84, d6, None),
        (14.953, 0.17, 1.7725),
        (1.554, 0.76, None),
        (-3.46, 0.15, 1.6968),
        (2.264, 0.22, None),  # 10
        (2.672, 0.52, 1.84666),
        (13.95, d12, None),
        (0.0, 0.33, None),
        (5.361, 0.76, 1.58313),
        (-3.035, 0.03, None),  # 15
        (-2.81, 0.22, 1.60342),
        (-5.676, d17, None),
        (3.741, 0.17, 1.84666),
        (1.961, 0.74, 1.51823),
        (-6.84, 0.22, None),  # 20
        (25.641, 0.41, 1.51823),
        (-10.398, 1.09, None),
        (0.0, 1.09, 1.51633),
        (0.0, d24, None),  # 24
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

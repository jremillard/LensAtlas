"""Zoom lens, 12 elements, 4.8 to 14.4 mm, f/2.8 to 4.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.24  # no value depends on it

POSITIONS = {  # d2, d7, d10, d16, d24
    1: (1.43242, 10.61016, 8.71208, 0.90211, -0.006954678),
    2: (7.53979, 4.5028, 6.01416, 3.60003, -0.007331132),
    3: (10.04047, 2.00212, 1.41509, 8.1991, -0.009885067),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -0.00036075, -1.0505e-06, -6.7194e-08),
}  # fmt: skip


def rows(d2, d7, d10, d16, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (36.2992, 3.0, 1.51633),  # 1
        (-157.825, d2, None),
        (41.8214, 1.0, 1.7725),
        (6.9783, 4.9592, None),
        (-19.684, 1.0, 1.48749),  # 5
        (11.1778, 1.8, 1.84666),
        (24.5817, d7, None),
        (17.7652, 1.3, 1.51633),
        (35.2411, 1.0, None),
        (0.0, d10, None),  # 10
        (7.1767, 3.5312, 1.6779),
        (-96.4251, 0.0, None),
        (22.1881, 1.0, 1.84666),
        (6.6315, 0.9544, None),
        (28.0121, 2.2, 1.6968),  # 15
        (-14.4998, d16, None),
        (0.0, 4.0, 1.51633),
        (0.0, 1.0, None),
        (0.0, 2.1, 1.51633),
        (0.0, 4.22, 1.617),  # 20
        (0.0, 1.0, None),
        (0.0, 0.8, 1.51633),
        (0.0, 1.1982, None),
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

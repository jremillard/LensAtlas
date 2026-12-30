"""Zoom lens, 11 elements, 39.319 to 137.033 mm, f/4.96 to 11.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d20
    1: (3.697, 12.35743, 8.28699),
    2: (12.569, 5.79601, 30.85587),
    3: (18.74777, 2.20674, 58.84557),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-0.0859, 7.1654e-05, 2.9034e-07, -2.2409e-09, -1.9366e-10),
    14: (-4.9241, 3.2424e-05, 8.8177e-08, -1.2634e-09, 1.4913e-11),
}  # fmt: skip


def rows(d4, d13, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (-36.126, 1.2, 1.84666),  # 1
        (-54.447, 0.2, None),
        (25.517, 2.4505, 1.497),
        (-133.228, d4, None),
        (0.0, 2.0, None),  # 5
        (-16.953, 1.0, 1.7725),
        (8.754, 3.3498, 1.69895),
        (-73.091, 0.2, None),
        (28.831, 3.1237, 1.58913),
        (-19.344, 0.7122, None),  # 10
        (-26.517, 1.0, 1.80518),
        (26.517, 3.63, 1.6968),
        (-14.705, d13, None),
        (-38.4185, 0.25, 1.53416),
        (-47.495, 1.3, 1.7725),  # 15
        (47.495, 0.1, None),
        (33.393, 3.559, 1.80518),
        (-194.382, 4.5556, None),
        (-14.652, 1.5, 1.6968),
        (-493.184, d20, None),  # 20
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

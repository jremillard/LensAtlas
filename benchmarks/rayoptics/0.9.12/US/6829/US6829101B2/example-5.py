"""Zoom lens, 11 elements, 6.39641 to 62.70339 mm, f/2.8054 to 3.6279. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.32  # no value depends on it

POSITIONS = {  # d6, d11, d12, d18, d20
    1: (1.0, 23.4021, 5.09401, 3.9566, 4.90851),
    2: (13.0407, 11.36142, 0.98072, 5.2741, 7.7043),
    3: (22.20214, 2.2, 0.8, 10.93142, 2.22767),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.97, 3.5298e-05, 1.0823e-07, 1.1598e-09, 0.0),
    19: (0.451, -0.00025179, -1.854e-05, 1.2085e-06, -4.1443e-08),
    20: (29.8002, -0.00025326, -1.5387e-05, 9.5607e-07, -2.7511e-08),
}  # fmt: skip


def rows(d6, d11, d12, d18, d20):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (44.6556, 1.8, 1.84666),  # 1
        (30.0106, 0.16, None),
        (30.8829, 6.15, 1.497),
        (-626.859, 0.15, None),
        (26.1624, 4.25, 1.618),  # 5
        (97.7276, d6, None),
        (102.2113, 1.1, 1.883),
        (8.211, 4.2, None),
        (-24.5554, 0.85, 1.51742),
        (9.9994, 3.55, 1.84666),  # 10
        (53.5317, d11, None),
        (0.0, d12, None),
        (7.8453, 3.5, 1.58913),
        (-10.8879, 0.8, 1.72916),
        (-26.0761, 0.2, None),  # 15
        (9.9883, 2.2, 1.497),
        (54.8075, 0.8, 1.71736),
        (5.0104, d18, None),
        (13.8018, 2.9, 1.58913),
        (-33.2179, d20, None),  # 20
        (0.0, 1.2, 1.51633),
        (0.0, 1.1, 1.54771),
        (0.0, 0.8, None),
        (0.0, 0.75, 1.51633),
        (0.0, 1.2, None),  # 25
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

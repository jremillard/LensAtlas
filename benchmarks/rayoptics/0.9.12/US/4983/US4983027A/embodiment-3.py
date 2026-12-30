"""Zoom lens, 11 elements, 36.2 to 100 mm, f/4.4 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d15, d20
    1: (2.0, 14.846, 7.426596),
    2: (8.846, 8.0, 21.92279),
    3: (14.47, 2.376, 43.90575),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (0.0, -0.0002648, 1.5451e-06, -1.4177e-07, -6.9351e-11, 3.0671e-12),
    16: (0.0, 6.6667e-05, 3.7242e-07, -1.3112e-08, 1.6514e-10, -7.1339e-13),
}  # fmt: skip


def rows(d5, d15, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (50.413, 1.5, 1.84666),  # 1
        (28.547, 2.7, 1.5168),
        (117.067, 0.15, None),
        (17.509, 2.8, 1.5168),
        (53.444, d5, None),  # 5
        (-51.746, 1.1, 1.7725),
        (10.906, 0.529, None),
        (11.333, 1.8, 1.84666),
        (29.859, 3.0, None),
        (65.716, 1.6, 1.4914),  # 10
        (-28.678, 0.74, None),
        (-30.247, 1.0, 1.80518),
        (26.325, 0.8, None),
        (25.151, 3.7, 1.6783),
        (-12.053, d15, None),  # 15
        (-29.707, 2.5, 1.4914),
        (-19.405, 1.936, None),
        (-12.928, 1.5, 1.781),
        (67.044, 2.5, 1.8466),
        (-179.717, d20, None),  # 20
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

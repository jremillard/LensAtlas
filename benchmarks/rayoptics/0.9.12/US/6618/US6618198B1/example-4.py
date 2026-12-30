"""Zoom lens for reflex cameras, 10 elements, 29.5 to 76.08 mm, f/3.5 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d16, d20, d21
    1: (37.7, 2.34, 15.0, 0.0, 42.91628),
    2: (11.3, 8.93, 8.42, 10.49, 42.89432),
    3: (0.86, 15.51, 1.84, 20.98, 42.88444),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (0.0, 7.335475e-06, -2.472863e-08, 4.115772e-10, -1.490244e-12),
}  # fmt: skip


def rows(d6, d12, d16, d20, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (54.782, 1.8, 1.7725),  # 1
        (23.79, 6.9, None),
        (-626.792, 1.6, 1.7725),
        (38.638, 0.5, None),
        (31.839, 3.9, 1.80518),  # 5
        (79.657, d6, None),
        (54.334, 1.45, 1.84666),
        (24.872, 0.12, None),
        (25.99, 4.0, 1.6968),
        (-193.042, 0.1, None),  # 10
        (33.276, 3.15, 1.6968),
        (-203.247, d12, None),
        (0.0, 1.75, None),
        (-45.434, 2.1, 1.85026),
        (-22.412, 1.3, 1.60311),  # 15
        (51.298, d16, None),
        (151.346, 1.0, 1.71736),
        (26.62, 0.4, None),
        (29.218, 6.0, 1.58313),
        (-42.587, d20, None),  # 20
        (0.0, d21, None),  # 21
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

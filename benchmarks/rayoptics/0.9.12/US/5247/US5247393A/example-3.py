"""Zoom lens, 11 elements, 1 to 7.6 mm, f/2.25 to 3.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d11, d21
    1: (0.14, 1.65, 0.48, 0.7910151),
    2: (1.97, 0.72, 0.35, 1.167223),
    3: (2.45, 0.21, 0.21, 0.7942866),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, -0.0034669, -0.000426381, -0.000357509),
    12: (0.0, -0.112648, -0.0398839, -0.0125664),
}  # fmt: skip


def rows(d5, d10, d11, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (31.4347, 0.1389, 1.80518),  # 1
        (4.7676, 0.5278, 1.51633),
        (-4.498, 0.0278, None),
        (2.0589, 0.4028, 1.49171),
        (5.4294, d5, None),  # 5
        (1.9414, 0.0694, 1.834),
        (0.936, 0.2911, None),
        (-1.1284, 0.0694, 1.7725),
        (0.8463, 0.2917, 1.84666),
        (12.2571, d10, None),  # 10
        (0.0, d11, None),
        (1.2488, 0.4901, 1.49171),
        (-1.7824, 0.0356, None),
        (-1.4309, 0.0694, 1.84666),
        (-3.5921, 0.0278, None),  # 15
        (-6.4673, 0.4167, 1.51633),
        (-1.4396, 1.2477, None),
        (1.1735, 0.5181, 1.49171),
        (3.401, 0.1755, None),
        (-0.9551, 0.0694, 1.84666),  # 20
        (-1.6966, d21, None),  # 21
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

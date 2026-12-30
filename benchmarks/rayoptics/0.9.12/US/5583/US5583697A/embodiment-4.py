"""Zoom lens, 11 elements, 1 to 11.98 mm, f/1.85 to 2.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d18, d23
    1: (0.18, 4.05, 1.5, 0.5366749),
    2: (2.57, 1.66, 0.55, 1.487273),
    3: (3.97, 0.26, 1.41, 0.6239605),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (6.154, -0.022087, -0.0044972, 0.0007248, -0.00034252),
}  # fmt: skip


def rows(d5, d11, d18, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (9.0374, 0.2554, 1.84666),  # 1
        (4.7492, 1.0806, 1.60311),
        (-91.1602, 0.0393, None),
        (4.1983, 0.5992, 1.713),
        (11.4013, d5, None),  # 5
        (7.3787, 0.1179, 1.83481),
        (1.1897, 0.5206, None),
        (-2.2785, 0.1179, 1.7725),
        (2.2785, 0.1681, None),
        (2.7355, 0.3536, 1.84666),  # 10
        (-10.9582, d11, None),
        (0.0, 0.22, None),
        (4.7866, 0.533, 1.58313),
        (-6.1386, 0.0295, None),
        (2.1946, 0.6133, 1.63854),  # 15
        (-8.7737, 0.0977, None),
        (10.0688, 0.1375, 1.80518),
        (1.7171, d18, None),
        (1.9982, 0.1179, 1.8061),
        (1.1685, 0.7419, 1.51633),  # 20
        (-5.074, 0.5894, None),
        (0.0, 0.9823, 1.51633),
        (0.0, d23, None),  # 23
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

"""Zoom lens, 12 elements, 4.8 to 14.4 mm, f/2.8 to 4.27. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.24  # no value depends on it

POSITIONS = {  # d2, d8, d11, d17, d25
    1: (1.29761, 10.58862, 9.84483, 0.99433, 0.0001382234),
    2: (7.1031, 4.78313, 6.54027, 4.29889, 0.0001397176),
    3: (9.88411, 2.00212, 1.5, 9.33916, 3.76195e-05),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.00022891, -2.1934e-06, -7.445e-08),
}  # fmt: skip


def rows(d2, d8, d11, d17, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (30.9414, 3.0, 1.51633),  # 1
        (-405.6934, d2, None),
        (15.1541, 1.0, 1.7725),
        (4.9491, 5.4245, None),
        (-27.8407, 1.1026, 1.72916),  # 5
        (15.5236, 0.3119, None),
        (9.1363, 1.8, 1.84666),
        (14.9186, d8, None),
        (0.0, 1.0, None),
        (-23.6198, 1.3, 1.60311),  # 10
        (-11.1802, d11, None),
        (6.9398, 3.46, 1.6779),
        (60.1072, 0.1285, None),
        (19.8796, 1.0, 1.84666),
        (6.3091, 0.8753, None),  # 15
        (22.7725, 2.2, 1.6968),
        (-18.9361, d17, None),
        (0.0, 4.0, 1.51633),
        (0.0, 1.0, None),
        (0.0, 2.1, 1.51633),  # 20
        (0.0, 4.22, 1.617),
        (0.0, 1.0, None),
        (0.0, 0.8, 1.51633),
        (0.0, 1.2, None),
        (0.0, d25, None),  # 25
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

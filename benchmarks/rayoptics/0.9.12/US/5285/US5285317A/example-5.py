"""Zoom lens, 11 elements, 6.69 to 50.54 mm, f/1.83 to 2.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.33  # no value depends on it

POSITIONS = {  # d5, d10, d19, d21, d25
    1: (1.0, 13.667, 3.909, 1.34, 0.09948547),
    2: (8.237, 6.43, 7.228, 5.257, 0.100282),
    3: (13.667, 1.0, 13.322, 4.593, 0.1004926),
}

ASPHERES = {  # surface: K, A4, A6, A8
    20: (0.0, -0.00032744, -8.5716e-07, -7.3694e-08),
}  # fmt: skip


def rows(d5, d10, d19, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (127.5416, 1.0, 1.78472),  # 1
        (22.6581, 6.1, 1.6223),
        (-41.984, 0.15, None),
        (17.7103, 3.4, 1.6223),
        (45.8593, d5, None),  # 5
        (46.3086, 0.8423, 1.60311),
        (6.1788, 2.5, None),
        (-6.4674, 0.8, 1.60311),
        (9.9355, 2.9405, 1.84666),
        (103.2042, d10, None),  # 10
        (0.0, 1.5, None),
        (49.2768, 2.4, 1.51633),
        (-21.6882, 0.2, None),
        (14.6171, 3.0, 1.51633),
        (-143.1952, 0.2, None),  # 15
        (7.8174, 4.6991, 1.51633),
        (276.0987, 0.4717, None),
        (-52.138, 1.0, 1.78472),
        (6.4186, d19, None),
        (7.585, 3.3, 1.51633),  # 20
        (-400.1371, d21, None),
        (0.0, 5.1, 1.54771),
        (0.0, 1.21, None),
        (0.0, 0.6, 1.48749),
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

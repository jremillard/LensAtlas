"""Zoom lens, 11 elements, 1 to 9.75 mm, f/1.85 to 2.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d17, d22
    1: (0.15, 2.85, 1.86, 0.3035464),
    2: (2.22, 0.78, 1.11, 1.060006),
    3: (2.8, 0.19, 1.89, 0.3122319),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-13.16, 0.02207, -0.009331, -0.00157, 0.002801),
    14: (-0.4979, -0.01037, 0.0001652, 0.0005116, 0.0),
    18: (-1.937, 0.01339, -0.0114, 0.0123, -0.0002217),
}  # fmt: skip


def rows(d5, d10, d17, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (13.453, 0.18, 1.84666),  # 1
        (4.446, 1.29, 1.69679),
        (-13.988, 0.04, None),
        (3.223, 0.6, 1.77249),
        (6.152, d5, None),  # 5
        (5.79, 0.14, 1.88299),
        (1.116, 0.53, None),
        (-1.274, 0.12, 1.6935),
        (1.679, 0.44, 1.84666),
        (-8.414, d10, None),  # 10
        (3.966, 0.29, 1.6691),
        (23.81, 0.24, None),
        (0.0, 0.33, None),
        (1.637, 0.45, 1.58312),
        (-14.062, 0.02, None),  # 15
        (2.342, 0.14, 1.84666),
        (1.365, d17, None),
        (2.331, 0.6, 1.58312),
        (-1.69, 0.12, 1.84666),
        (-3.598, 0.71, None),  # 20
        (0.0, 0.88, 1.51633),
        (0.0, d22, None),  # 22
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

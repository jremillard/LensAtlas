"""Zoom lens, 10 elements, 28.8 to 82.5 mm, f/4.1 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d12, d16, d20
    1: (1.0, 11.304, 7.0, 5.0, 37.725319),
    2: (5.547, 5.441, 3.0, 2.5, 52.087742),
    3: (15.315, 1.5, 1.0, 0.5, 58.027415),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, 8.1757e-09, 5.9226e-11, 9.3066e-14),
    6: (0.0, -1.256e-05, 0.0, 0.0),
    8: (0.0, -2.7986e-05, 3.9793e-08, 1.0728e-09),
    9: (0.0, -4.3677e-05, 1.9763e-08, 2.0699e-09),
    10: (0.0, -2.1178e-05, 7.3876e-08, -6.2237e-10),
    11: (0.0, -4.5681e-05, 5.612e-08, -1.5097e-09),
    13: (0.0, 3.6245e-06, 6.482e-08, 2.3685e-09),
    16: (0.0, 2.8775e-05, 1.9246e-07, 2.4351e-09),
    17: (0.0, -3.5488e-05, 6.4172e-08, -1.3699e-10),
}  # fmt: skip


def rows(d5, d11, d12, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (63.587, 1.2, 1.84666),  # 1
        (42.778, 6.5, 1.67),
        (406.876, 0.1, None),
        (25.817, 4.0, 1.6968),
        (35.048, d5, None),  # 5
        (47.975, 1.7, 1.85),
        (11.976, 6.0, None),
        (452.0, 2.5, 1.72),
        (20.735, 1.5, None),
        (30.815, 2.5, 1.80518),  # 10
        (400.072, d11, None),
        (0.0, d12, None),
        (18.014, 6.0, 1.51823),
        (-37.98, 0.2, None),
        (-34.527, 2.0, 1.6815),  # 15
        (-77.673, d16, None),
        (31.242, 3.0, 1.51823),
        (-32.686, 1.5, None),
        (49.513, 2.0, 1.84666),
        (17.759, d20, None),  # 20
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

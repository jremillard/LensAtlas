"""Zoom lens, 13 elements, 9.16 to 35.3 mm, f/2.05 to 2.49. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.46  # no value depends on it

POSITIONS = {  # d5, d12, d13, d19, d24, d30
    1: (0.8804, 30.9303, 11.1877, 7.3958, 5.566, 1.239569),
    2: (18.7111, 13.0996, 7.7807, 7.945, 8.4238, 1.239494),
    3: (29.552, 2.2587, 1.4564, 10.4206, 12.2724, 1.239476),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, -2.1816e-05, 9.8035e-08, -2.5355e-09, 1.9054e-11),
    24: (0.0, 3.0621e-05, 6.6393e-08, -1.0798e-09, 5.0284e-12),
}  # fmt: skip


def rows(d5, d12, d13, d19, d24, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (68.6817, 2.8, 1.84666),  # 1
        (45.6399, 8.0814, 1.618),
        (226.7373, 0.2, None),
        (49.1649, 5.1284, 1.60311),
        (119.8605, d5, None),  # 5
        (64.4681, 1.7754, 1.757),
        (12.8109, 6.3325, None),
        (276.8192, 1.6461, 1.84666),
        (41.3351, 2.5797, None),
        (-78.8208, 1.25, 1.48749),  # 10
        (17.5742, 5.4681, 1.80518),
        (210.1617, d12, None),
        (0.0, d13, None),
        (26.9931, 2.55, 1.80518),
        (53.7813, 2.427, None),  # 15
        (22.0535, 3.3878, 1.6935),
        (-92.9959, 0.15, None),
        (39.6778, 0.9895, 1.80518),
        (15.4071, d19, None),
        (-10.1173, 1.0337, 1.80518),  # 20
        (-19.4244, 3.3259, 1.618),
        (-11.6334, 0.15, None),
        (24.8042, 4.6073, 1.497),
        (-28.4393, d24, None),
        (0.0, 17.0, 1.51633),  # 25
        (0.0, 1.0, None),
        (0.0, 1.6, 1.54771),
        (0.0, 1.0, None),
        (0.0, 0.75, 1.523),
        (0.0, d30, None),  # 30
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

"""Zoom lens, 6 elements, 5.2 to 14.4 mm, f/2.9 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.26  # no value depends on it

POSITIONS = {  # d4, d10, d13
    1: (13.11, 4.82, 0.8751171),
    2: (6.44, 8.52, 0.8801994),
    3: (2.39, 14.74, 0.8933076),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.282695, -0.0002826525, 1.971951e-05, -5.887686e-07, 7.72451e-09),
    2: (-1.78009, 0.001803997, -4.271172e-06, 6.618535e-07, -1.738877e-08),
    9: (1.510877, -0.001615613, -0.0003162416, -3.309882e-05, -1.462002e-07),
    10: (-3.834706, 0.006604927, -0.0002519868, -2.436108e-05, -1.082942e-07),
}  # fmt: skip


def rows(d4, d10, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (55.1184, 1.0, 1.80348),  # 1
        (4.1, 1.4, None),
        (7.0428, 2.19, 1.84666),
        (19.3593, d4, None),
        (0.0, 0.5, None),  # 5
        (5.437, 2.99, 1.7725),
        (-5.437, 0.56, 1.72151),
        (9.8887, 0.45, None),
        (5.7325, 1.0, 1.50869),
        (5.3643, d10, None),  # 10
        (20.8289, 1.7, 1.50869),
        (-18.5391, 2.98, None),
        (0.0, d13, None),  # 13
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

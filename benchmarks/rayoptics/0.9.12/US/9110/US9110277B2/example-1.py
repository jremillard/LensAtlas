"""Projection zoom lens, 9 elements, 14.37 to 17.24 mm, f/1.58 to 1.67. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.71  # no value depends on it

POSITIONS = {  # d2, d6, d9, d16
    1: (8.29, 16.29, 7.08, 1.0),
    2: (7.27, 12.13, 8.89, 4.06),
    3: (7.97, 6.75, 9.74, 7.88),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -3.0644e-08, 0.0, 0.0, 0.0),
    4: (-0.5769, -1.9978e-05, -3.7924e-08, -6.716e-11, -1.497e-13),
    14: (0.0, 1.9114e-05, 7.0588e-08, 2.316e-10, 0.0),
}  # fmt: skip


def rows(d2, d6, d9, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (48.694, 1.8, 1.62299),  # 1
        (17.749, d2, None),
        (45.0, 2.2, 1.51633),
        (16.332, 7.83, None),
        (33.72, 4.0, 1.80518),  # 5
        (98.124, d6, None),
        (36.887, 5.6, 1.72342),
        (-24.965, 1.2, 1.69895),
        (-777.034, d9, None),
        (0.0, 8.27, None),  # 10
        (-14.56, 1.6, 1.80518),
        (122.854, 0.8, None),
        (-98.298, 4.0, 1.58913),
        (-21.542, 1.13, None),
        (-2909.418, 6.2, 1.51633),  # 15
        (-17.032, d16, None),
        (34.29, 5.0, 1.58913),
        (-133.479, 6.0, None),
        (0.0, 25.75, 1.51633),
        (0.0, 3.35, None),  # 20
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

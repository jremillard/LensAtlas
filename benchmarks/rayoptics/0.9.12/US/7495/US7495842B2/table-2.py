"""Zoom projection lens, 14 elements, 15.93 to 30.76 mm, f/2.29 to 3.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d2, d13, d25, d27
    1: (1.02, 25.28, 34.0, 0.4835482),
    2: (5.24, 8.02, 47.03, 0.4845589),
    3: (1.87, 1.07, 57.35, 0.4715205),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-54.6543, 6.81597e-05, -2.47163e-07, 1.98221e-09, -9.10846e-12, 2.40978e-14),
    20: (-162.566, 1.10932e-05, 5.15512e-08, -1.32843e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d13, d25, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (71.939, 2.0, 1.713),  # 1
        (50.0, d2, None),
        (61.853, 2.54, 1.7433),
        (15.065, 5.34, None),
        (-36.392, 8.05, 1.7725),  # 5
        (96.497, 3.69, 1.72342),
        (-32.833, 2.08, None),
        (-14.251, 2.0, 1.7725),
        (-31.192, 0.2, None),
        (266.513, 4.55, 1.70154),  # 10
        (-21.367, 0.72, None),
        (-19.951, 2.0, 1.6968),
        (-45.206, d13, None),
        (30.009, 4.79, 1.497),
        (-251.076, 0.2, None),  # 15
        (28.787, 4.5, 1.48749),
        (-517.469, 5.01, None),
        (-41.735, 1.0, 1.8042),
        (17.162, 5.92, 1.5176),
        (-118.068, 0.3, None),  # 20
        (29.562, 6.96, 1.51823),
        (-26.876, 0.2, None),
        (-530.464, 1.2, 1.8042),
        (16.748, 7.13, 1.48749),
        (-43.293, d25, None),  # 25
        (0.0, 3.0, 1.48745),
        (0.0, d27, None),  # 27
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

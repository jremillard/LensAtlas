"""Zoom lens, 11 elements, 28.8 to 101.9 mm, f/4.3 to 9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d15, d21
    1: (11.5, 3.0, 8.23, 7.442538),
    2: (8.18, 5.48, 3.28, 26.4728),
    3: (0.84, 9.16, 0.89, 52.93716),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (4.423, -0.0001338, -1.129e-06, -1.539e-08),
    14: (1.573, 1.443e-05, 2.847e-07, 8.847e-10),
}  # fmt: skip


def rows(d5, d9, d15, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (3404.17, 2.3, 1.62004),  # 1
        (-57.38, 0.7, None),
        (-36.48, 1.2, 1.77249),
        (32.86, 2.5, 1.84666),
        (122.84, d5, None),  # 5
        (18.9, 1.0, 1.84666),
        (12.83, 3.7, 1.48749),
        (-30.3, 0.8, None),
        (0.0, d9, None),
        (-24.3, 1.0, 1.80518),  # 10
        (-50.4, 0.33, None),
        (-26.42, 6.34, 1.56883),
        (-11.46, 0.3, None),
        (-20.57, 2.4, 1.58312),
        (-14.03, d15, None),  # 15
        (-33.15, 2.8, 1.76182),
        (-17.96, 0.48, None),
        (-28.79, 1.3, 1.804),
        (-191.8, 4.92, None),
        (-14.04, 1.5, 1.71299),  # 20
        (496.93, d21, None),  # 21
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

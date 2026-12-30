"""Zoom lens, 17 elements, 37.69 to 278.76 mm, f/4.23 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d22, d28, d31
    1: (1.4, 24.29, 23.69, 3.35, 49.32613),
    2: (35.54, 13.71, 16.06, 5.06, 62.53885),
    3: (56.58, 1.13, 9.62, 0.61, 79.91414),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (-0.253119, -3.15057e-06, -1.14982e-09, 1.61534e-11),
}  # fmt: skip


def rows(d5, d13, d22, d28, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (104.18, 2.5, 1.84665),  # 1
        (64.78, 10.6, 1.48749),
        (-1497.98, 0.15, None),
        (68.96, 6.9, 1.60311),
        (325.78, d5, None),  # 5
        (45.68, 1.8, 1.804),
        (16.23, 6.8, None),
        (-42.49, 1.7, 1.77249),
        (66.29, 0.2, None),
        (29.37, 5.0, 1.84665),  # 10
        (-47.45, 0.76, None),
        (-31.24, 1.5, 1.88299),
        (115.08, d13, None),
        (0.0, 1.0, None),
        (24.76, 4.8, 1.58312),  # 15
        (-56.87, 0.2, None),
        (55.0, 5.0, 1.51633),
        (-27.15, 1.3, 1.8348),
        (41277.95, 0.2, None),
        (24.64, 4.0, 1.51633),  # 20
        (-95.27, 1.2, 1.8348),
        (20.04, d22, None),
        (-33992.31, 4.6, 1.804),
        (-32.71, 1.47, None),
        (-26.2, 1.6, 1.84665),  # 25
        (-45.78, 0.2, None),
        (46.87, 6.2, 1.48749),
        (-82.81, d28, None),
        (117.91, 1.6, 1.71299),
        (30.03, 3.2, 1.84665),  # 30
        (36.35, d31, None),  # 31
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

"""Zoom lens, 8 elements, 7.12 to 20.74 mm, f/2.46 to 3.09. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.36  # no value depends on it

POSITIONS = {  # d2, d8, d14, d16, d18
    1: (0.6, 24.38, 6.2, 1.98, 2.00496),
    2: (4.42, 16.07, 7.47, 2.51, 2.013263),
    3: (7.37, 10.95, 8.26, 3.11, 2.0099),
    4: (12.18, 4.96, 9.53, 4.09, 1.994026),
    5: (16.13, 2.16, 11.0, 4.43, 1.98898),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.3973, -0.0001935, -5.3568e-06, 9.4519e-08, -1.3834e-09),
    15: (0.68658, -7.9908e-05, 2.092e-08, -1.1588e-10, -7.062e-11),
}  # fmt: skip


def rows(d2, d8, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (39.033, 3.72, 1.51633),  # 1
        (-305.34, d2, None),
        (43.246, 1.1, 1.834),
        (12.333, 3.79, None),
        (-131.086, 0.9, 1.744),  # 5
        (13.024, 1.61, None),
        (15.775, 2.96, 1.84666),
        (93.231, d8, None),
        (0.0, 1.2, None),
        (9.337, 1.9, 1.883),  # 10
        (317.699, 0.2, None),
        (11.319, 2.67, 1.7433),
        (-21.18, 0.9, 1.84666),
        (5.605, d14, None),
        (14.085, 2.06, 1.8061),  # 15
        (-425.794, d16, None),
        (0.0, 3.39, 1.51633),
        (0.0, d18, None),  # 18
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))

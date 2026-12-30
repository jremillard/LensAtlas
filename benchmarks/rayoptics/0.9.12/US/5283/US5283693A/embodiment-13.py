"""Zoom lens, 7 elements, 24.7 to 48.5 mm, f/4.65 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d6, d15
    1: (5.453, 8.688, 31.090762),
    2: (1.78, 5.277, 39.628814),
    3: (1.5, 0.5, 51.591536),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    5: (0.0, -1.6151e-05, -5.4579e-05, -4.114e-06, -2.3332e-08, -8.2596e-09, -1.8919e-09, -1.9337e-10, -1.0578e-11, -2.3857e-13, -2.5381e-14),
    12: (0.0, 0.0, -2.5333e-05, 0.0, -2.6488e-06, 0.0, -4.129e-09, 0.0, -2.6212e-11, 0.0, -1.3348e-13),
    13: (0.0, 0.0, 0.00010046, 0.0, -1.627e-06, 0.0, -1.4839e-08, 0.0, 1.6979e-10, 0.0, 1.6046e-12),
}  # fmt: skip


def rows(d5, d6, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (28.179, 1.838, 1.805),  # 1
        (9.862, 5.5, None),
        (22.194, 2.683, 1.80518),
        (47.568, 0.035, 1.5179),
        (26.527, d5, None),  # 5
        (0.0, d6, None),
        (12.678, 2.601, 1.67),
        (28.414, 2.028, None),
        (0.0, 2.2, None),
        (18.167, 2.385, 1.67),  # 10
        (-121.037, 0.998, None),
        (-367.482, 1.556, 1.84506),
        (22.731, 2.923, None),
        (-47.557, 1.761, 1.65446),
        (-30.983, d15, None),  # 15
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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

"""Zoom lens, 6 elements, 2.88 to 9.95 mm, f/1.35 to 3.01. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.14  # no value depends on it

POSITIONS = {  # d6, d7, d13, d15
    1: (10.8, 9.65, 1.0, 3.863475),
    2: (1.59, 0.5, 10.15, 3.878084),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    8: (0.08925, 0.0003, -0.000547, 8.16e-05, -9.83e-06, -9.3e-07, -3.85e-08, 6.43e-08, -6.24e-09, -1.33e-10, -1.7e-11, 2.62e-12, 7.32e-13, -1.59e-13, 3.37e-15),
    9: (-3.3457779, 0.000226, 6.53e-05, 2.68e-05, 1.45e-05, -7.78e-06, 1.26e-06, -6.49e-08, -1.36e-10, -4.86e-11, -6.64e-12, 1.18e-12, 2.25e-12, -5.26e-13, 3.38e-14),
}  # fmt: skip


def rows(d6, d7, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (24.3451, 0.8, 1.804),  # 1
        (6.0668, 4.12, None),
        (-17.4277, 0.7, 1.7725),
        (19.5461, 0.8, None),
        (16.7653, 2.2, 1.84666),  # 5
        (-584.5234, d6, None),
        (0.0, d7, None),
        (7.4627, 4.68, 1.6935),
        (-31.7372, 0.86, None),
        (14.1313, 0.65, 1.92286),  # 10
        (5.9827, 0.89, None),
        (10.3454, 2.86, 1.62299),
        (-24.8939, d13, None),
        (0.0, 4.0, 1.51633),
        (0.0, d15, None),  # 15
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
print(json.dumps(out))

"""Zoom lens, 7 elements, 2.85 to 8.27 mm, f/1.24 to 2.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.14  # no value depends on it

POSITIONS = {  # d6, d7, d13, d15, d17
    1: (18.47, 8.48, 3.35, 4.01, 1.03376),
    2: (5.21, 4.84, 3.34, 7.66, 1.03678),
    3: (3.03, 1.2, 3.33, 11.31, 1.0362),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (-1.7614, -3.01782e-05, -7.38647e-08, -3.1389e-08),
    9: (-1.53896, 7.98255e-05, -6.35391e-07, -2.20537e-08),
}  # fmt: skip


def rows(d6, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (31.612, 1.05, 1.883),  # 1
        (8.065, 5.62, None),
        (-28.881, 0.75, 1.60311),
        (13.568, 1.32, None),
        (15.702, 2.0, 1.92286),  # 5
        (39.527, d6, None),
        (0.0, d7, None),
        (13.032, 3.09, 1.6935),
        (-43.33, 0.23, None),
        (12.047, 3.87, 1.48749),  # 10
        (-30.488, 0.15, None),
        (19.494, 0.9, 1.92286),
        (6.809, d13, None),
        (16.944, 1.76, 1.6968),
        (-31.298, d15, None),  # 15
        (0.0, 2.0, 1.544),
        (0.0, d17, None),  # 17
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

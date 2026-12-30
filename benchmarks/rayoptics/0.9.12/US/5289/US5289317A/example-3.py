"""Zoom lens, 12 elements, 36.13 to 130.6 mm, f/3.6 to 8.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d18, d24
    1: (22.69, 8.82, 13.418924),
    2: (7.04, 4.14, 41.058923),
    3: (1.16, 1.16, 78.8236),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -1.96935e-05, -4.2762e-08, -2.11643e-11, -1.02294e-13),
}  # fmt: skip


def rows(d6, d18, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (75.2, 1.3, 1.816),  # 1
        (32.04, 3.7, None),
        (-183.91, 1.3, 1.7725),
        (32.19, 0.15, None),
        (19.7, 3.6, 1.58347),  # 5
        (105.2, d6, None),
        (289.44, 2.85, 1.497),
        (-31.11, 0.16, None),
        (27.68, 3.06, 1.48749),
        (-122.87, 1.02, 1.84666),  # 10
        (153.05, 0.15, None),
        (13.13, 2.7, 1.60311),
        (26.31, 3.0, None),
        (0.0, 0.7, None),
        (-167.1, 2.04, 1.834),  # 15
        (14.07, 1.22, None),
        (26.97, 2.6, 1.62606),
        (-33.53, d18, None),
        (-28.69, 2.7, 1.5927),
        (-16.21, 3.7, None),  # 20
        (-15.48, 1.2, 1.6968),
        (-26.35, 1.34, None),
        (-16.62, 1.2, 1.6968),
        (-39.59, d24, None),  # 24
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

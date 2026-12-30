"""Zoom lens, 9 elements, 35 to 70 mm, f/3.8 to 6.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d14, d18
    1: (2.803, 14.239, 5.998236),
    2: (10.732, 6.31, 20.964819),
    3: (16.485, 0.557, 40.664564),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 3.2739e-06, 9.9758e-07, -1.4751e-08),
    12: (0.0, 5.4808e-05, -5.0322e-07, 5.2177e-09),
}  # fmt: skip


def rows(d3, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (20.313, 1.7, 1.80518),  # 1
        (15.442, 3.5, 1.7725),
        (21.981, d3, None),
        (-33.275, 1.04, 1.744),
        (318.078, 0.7, None),  # 5
        (28.185, 2.3, 1.74077),
        (118.558, 1.0, None),
        (0.0, 1.0, None),
        (46.27, 1.91, 1.49216),
        (-20.055, 1.37, None),  # 10
        (-11.809, 1.0, 1.58362),
        (79.242, 1.0, None),
        (274.167, 3.61, 1.757),
        (-14.278, d14, None),
        (-24.661, 3.05, 1.61659),  # 15
        (-17.147, 3.24, None),
        (-17.341, 1.5, 1.726),
        (-752.222, d18, None),  # 18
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

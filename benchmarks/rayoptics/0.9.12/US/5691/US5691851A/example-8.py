"""Zoom lens, 14 elements, 35 to 115.28 mm, f/3.9 to 7.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d5, d10, d19, d25
    1: (1.12, 7.85, 2.87, 14.78, 5.680161),
    2: (3.95, 5.02, 14.95, 6.57, 23.224154),
    3: (7.44, 1.53, 31.69, 0.86, 47.151781),
}

ASPHERES = {  # surface: K, A4, A6, A8
    19: (-0.196, 5.69e-06, 2.67e-08, -6.8e-10),
}  # fmt: skip


def rows(d2, d5, d10, d19, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (-118.09, 3.0, 1.48749),  # 1
        (-60.06, d2, None),
        (-58.51, 2.4, 1.74077),
        (-61.41, 1.5, 1.60311),
        (38.15, d5, None),  # 5
        (34.34, 1.2, 1.84666),
        (27.04, 3.2, 1.48749),
        (-319.69, 0.15, None),
        (45.6, 2.8, 1.6516),
        (-166.18, d10, None),  # 10
        (-20.7, 1.0, 1.64769),
        (-62.94, 1.1, None),
        (0.0, 1.1, None),
        (6539.41, 0.85, 1.48749),
        (48.84, 2.18, 1.84666),  # 15
        (-45.73, 6.59, None),
        (51.35, 1.1, 1.84666),
        (13.56, 6.0, 1.58313),
        (-31.86, d19, None),
        (-39.44, 3.8, 1.84666),  # 20
        (-20.59, 0.15, None),
        (-26.82, 1.4, 1.7432),
        (-184.23, 3.83, None),
        (-25.14, 1.6, 1.72),
        (3454.63, d25, None),  # 25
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

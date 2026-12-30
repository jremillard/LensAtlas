"""Zoom lens, 8 elements, 52.5 to 9.24 mm, f/2.11 to 1.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d9, d10, d15, d17
    1: (27.966, 1.8, 6.0, 6.0, 12.084884),
    2: (13.562, 16.205, 3.016, 8.984, 12.083712),
    3: (1.0, 28.766, 5.628, 6.372, 12.084248),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.0, -7.3843e-06, -1.8456e-07, 9.591e-09),
    12: (0.0, 4.1179e-05, 1.6649e-07, -8.2331e-10),
    15: (0.0, 2.4259e-05, -2.0975e-08, -7.9092e-10),
}  # fmt: skip


def rows(d4, d9, d10, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (35.687, 1.4, 1.84666),  # 1
        (22.721, 1.5, None),
        (24.729, 5.3, 1.713),
        (-226.376, d4, None),
        (32.72, 1.0, 1.7725),  # 5
        (15.623, 2.7, None),
        (-23.49, 1.0, 1.713),
        (16.429, 2.7, 1.84666),
        (40.108, d9, None),
        (0.0, d10, None),  # 10
        (45.408, 2.9, 1.7425),
        (-56.653, 6.9, None),
        (-125.325, 5.9, 1.618),
        (-8.762, 1.3, 1.84666),
        (-12.962, d15, None),  # 15
        (0.0, 4.0, 1.5168),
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

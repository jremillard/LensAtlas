"""Zoom lens, 13 elements, 1 to 20.5 mm, f/2.87 to 5.74. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d14, d21, d24, d26
    1: (0.17, 3.98, 1.55, 1.08, 1.51, 0.345323),
    2: (5.83, 0.49, 0.24, 2.38, 3.01, 0.357127),
    3: (7.01, 0.26, 0.21, 5.72, 0.79, 0.361783),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-0.307164, -0.0104243, 0.0030076, -0.00993328, 0.00779403),
}  # fmt: skip


def rows(d5, d13, d14, d21, d24, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (13.689, 0.33, 1.8061),  # 1
        (5.772, 1.02, 1.496999),
        (286.543, 0.03, None),
        (6.59, 0.76, 1.691002),
        (57.149, d5, None),  # 5
        (12.921, 0.18, 1.882997),
        (1.829, 0.44, None),
        (6.079, 0.15, 1.834807),
        (1.881, 0.58, None),
        (-4.38, 0.14, 1.8061),  # 10
        (40.602, 0.02, None),
        (4.014, 0.28, 1.92286),
        (-13.918, d13, None),
        (0.0, d14, None),
        (1.821, 0.62, 1.583126),  # 15
        (-19.233, 0.55, None),
        (18.158, 0.21, 1.60562),
        (2.016, 0.05, None),
        (3.308, 0.12, 2.0033),
        (1.299, 0.39, 1.712995),  # 20
        (-13.296, d21, None),
        (3.503, 0.41, 1.754998),
        (-4.582, 0.1, 1.834),
        (274.04, d24, None),
        (0.0, 0.14, 1.51633),  # 25
        (0.0, d26, None),  # 26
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

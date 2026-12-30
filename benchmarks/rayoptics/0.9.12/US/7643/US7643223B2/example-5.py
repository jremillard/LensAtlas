"""Folded zoom lens for flat cameras, 5.07 to 17.4 mm, example 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.25  # no value depends on it

POSITIONS = {  # d6, d11, d14, d17
    1: (0.6, 10.6, 6.08, 1.51),
    2: (6.62, 4.58, 4.22, 3.37),
    3: (10.7, 0.5, 2.05, 5.54),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.000280087, 2.57808e-07, -6.141e-09, 0.0),
    5: (0.0, -9.94851e-05, -1.07743e-06, 6.82436e-09, -7.48279e-12),
    6: (0.0, 0.000176563, -1.61036e-06, 2.96282e-08, -5.43384e-11),
    12: (0.0, 0.00019078, 1.24591e-05, 1.38666e-06, 3.36379e-08),
    13: (0.0, 0.000539898, 7.51223e-06, 3.65925e-06, -5.29379e-08),
    15: (0.0, -0.000416938, 3.24274e-05, -4.85028e-06, 2.36668e-07),
}  # fmt: skip


def rows(d6, d11, d14, d17):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (-215.357, 0.8, 2.0017),  # 1
        (11.627, 1.81, None),
        (0.0, 8.4, 1.816),
        (0.0, 0.3, None),
        (9.196, 2.58, 1.80139),  # 5
        (2066.991, d6, None),
        (-101.388, 0.5, 1.883),
        (10.175, 1.11, None),
        (-102.211, 1.3, 1.92286),
        (-7.495, 0.46, 1.883),  # 10
        (19.286, d11, None),
        (7.438, 1.55, 1.6779),
        (48.124, 1.0, None),
        (0.0, d14, None),
        (8.066, 3.27, 1.62299),  # 15
        (-6.213, 0.54, 1.92286),
        (-12.576, d17, None),
        (-12.055, 0.5, 2.0033),
        (6.159, 3.27, 1.51633),
        (-12.008, 0.96, None),  # 20
        (11.752, 1.8, 1.84666),
        (13.545, 2.44, None),
        (0.0, 0.5, 1.5168),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.5168),  # 25
        (0.0, 0.37, None),  # 26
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

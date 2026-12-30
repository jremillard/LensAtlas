"""Zoom lens, 11 elements, 17.5 to 54 mm, f/3.6 to 5.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.87  # no value depends on it

POSITIONS = {  # d8, d14, d17, d21
    1: (32.55, 1.47, 8.49, 34.363832),
    2: (12.08, 4.38, 5.58, 46.569804),
    3: (2.63, 7.85, 2.11, 64.878125),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    19: (0.0, 4.24038e-05, 3.10416e-07, -3.53201e-09, 2.18966e-11, 2.40267e-15),
}  # fmt: skip


def rows(d8, d14, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (85.783, 3.6, 1.51633),  # 1
        (1466.008, 0.12, None),
        (63.138, 1.7, 1.622992),
        (13.852, 8.6, None),
        (-206.618, 1.3, 1.622992),  # 5
        (26.703, 0.12, None),
        (19.567, 3.1, 1.84666),
        (31.787, d8, None),
        (165.349, 1.8, 1.517417),
        (-32.899, 0.5, None),  # 10
        (0.0, 2.5, None),
        (15.758, 0.7, 1.84666),
        (11.294, 3.96, 1.48749),
        (-64.716, d14, None),
        (-32.828, 0.8, 1.625882),  # 15
        (10.201, 2.75, 1.740769),
        (31.933, d17, None),
        (-30.844, 1.4, 1.58306),
        (-50.485, 0.21, None),
        (-107.67, 4.0, 1.51633),  # 20
        (-16.361, d21, None),  # 21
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

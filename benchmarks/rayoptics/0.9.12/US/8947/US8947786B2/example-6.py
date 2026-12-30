"""Zoom lens, 11 elements, 2.83 to 9.78 mm, f/1.66 to 3.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.14  # no value depends on it

POSITIONS = {  # d12, d13, d21
    1: (20.33, 10.68, 5.0),
    2: (3.36, 6.02, 9.66),
    3: (1.75, 1.35, 14.33),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    11: (0.51153, 1.53135e-05, -1.29918e-05, 1.94259e-05, 7.40611e-07, -5.54297e-07, 5.99262e-08, 1.47489e-08, -2.43655e-09, -3.38052e-10, 3.75883e-11, 1.24004e-11, -4.47876e-13, -1.48667e-13, 1.20344e-14, -6.53848e-15, 1.04376e-15, -1.23871e-17, -3.20724e-18),
    12: (614.778, 3.14953e-05, -0.000116531, 1.55138e-05, -1.12166e-06, 4.94743e-07, -8.80325e-08, -3.1169e-09, 3.41963e-10, 4.31856e-11, 1.35997e-11, 6.03476e-12, -3.08367e-13, -9.66016e-14, -1.44382e-14, 1.17954e-15, 1.04623e-16, 4.05854e-17, -4.27019e-18),
    14: (1.62093, 0.000277736, -0.000370481, 6.59883e-05, -9.43399e-06, -2.12829e-06, 1.2182e-07, 3.00776e-07, -4.88086e-08, -7.6449e-09, -1.09076e-09, 6.67504e-10, 5.22823e-11, -7.65012e-12, -3.68007e-12, -3.71267e-13, 5.11984e-14, 4.47149e-14, -5.79184e-15),
    15: (-340310.0, 0.000356285, 0.000920485, -0.00032879, 0.000108164, -7.01381e-06, -1.76498e-06, -4.43984e-08, 7.40475e-08, 1.12159e-08, -2.84552e-09, 2.08904e-10, -1.34547e-10, 3.97671e-12, 3.08415e-12, 3.04669e-13, -3.29915e-15, -2.01036e-14, 1.27668e-15),
}  # fmt: skip


def rows(d12, d13, d21):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (23.503, 5.5, 1.7859),  # 1
        (13.33, 3.02, None),
        (18.0008, 1.21, 1.7859),
        (10.8276, 2.94, None),
        (18.4459, 1.41, 1.90366),  # 5
        (8.3087, 3.71, None),
        (50.372, 2.42, 1.68003),
        (14.1335, 1.18, None),
        (35.6214, 4.23, 1.84666),
        (-24.7565, 0.1, None),  # 10
        (-25.0839, 0.8, 1.72784),
        (-415.6721, d12, None),
        (0.0, d13, None),
        (9.1958, 2.16, 1.56865),
        (420.7237, 0.68, None),  # 15
        (19.7026, 0.8, 1.78461),
        (9.5204, 3.88, 1.43875),
        (-9.5965, 0.1, None),
        (30.7434, 1.54, 1.7894),
        (5.9257, 3.74, 1.43875),  # 20
        (-60.0767, d21, None),
        (0.0, 1.5, 1.51633),
        (0.0, 2.01, None),  # 23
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

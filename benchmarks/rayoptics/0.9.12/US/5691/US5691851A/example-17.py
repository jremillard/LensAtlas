"""Zoom lens, 11 elements, 28.86 to 101.51 mm, f/3.57 to 9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d6, d9, d15, d21
    1: (1.1, 9.38, 1.94, 11.23, 6.992253),
    2: (1.47, 5.75, 5.81, 4.69, 26.700988),
    3: (3.38, 0.8, 8.87, 0.79, 57.205699),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (5.04, -4.96e-05, -1.08e-07, -1.67e-09),
    15: (-2.77, -0.00011, 1.43e-07, 1.38e-10),
}  # fmt: skip


def rows(d2, d6, d9, d15, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (157.01, 3.0, 1.51633),  # 1
        (-53.1, d2, None),
        (-36.16, 1.3, 1.804),
        (22.09, 1.47, None),
        (23.23, 2.5, 1.84665),  # 5
        (111.27, d6, None),
        (14.89, 0.9, 1.84665),
        (10.8, 4.1, 1.49699),
        (-48.02, d9, None),
        (0.0, 1.3, None),  # 10
        (-23.66, 3.42, 1.80518),
        (-49.46, 0.91, None),
        (-39.81, 1.0, 1.65159),
        (120.33, 3.7, 1.77249),
        (-14.4, d15, None),  # 15
        (-25.86, 2.3, 1.84665),
        (-19.73, 0.3, None),
        (-26.17, 1.3, 1.69679),
        (-71.0, 3.04, None),
        (-18.67, 1.5, 1.77249),  # 20
        (-1220.31, d21, None),  # 21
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

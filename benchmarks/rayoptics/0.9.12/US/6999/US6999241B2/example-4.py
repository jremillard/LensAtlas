"""Zoom lens, 11 elements, 4.735 to 56.934 mm, f/2.816 to 2.818. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.24  # no value depends on it

POSITIONS = {  # d5, d12, d18, d20, d22
    1: (1.0, 21.5, 7.2, 1.0, 3.172858),
    2: (16.547, 5.953, 3.314, 4.869, 3.186273),
    3: (21.06, 1.44, 7.298, 0.902, 3.213348),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.290787, 7.42659e-05, -9.45583e-06, 4.14403e-07, -1.09933e-08),
    14: (-1.39931, -0.000176234, 5.34872e-07, -5.48708e-07, 8.9457e-09),
    15: (-0.966288, -0.00010719, -1.16524e-06, -4.24862e-07, 4.56042e-09),
    19: (-0.530841, 2.18369e-05, 4.25755e-06, -1.82715e-07, 1.22783e-09),
    20: (-45.3023, 5.43407e-05, 4.79802e-06, -2.64861e-07, 1.26562e-09),
}  # fmt: skip


def rows(d5, d12, d18, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (64.855, 1.3, 1.84666),  # 1
        (27.412, 6.55, 1.60311),
        (-149.171, 0.15, None),
        (22.681, 3.95, 1.7725),
        (57.358, d5, None),  # 5
        (57.358, 0.7, 1.834),
        (6.027, 2.75, None),
        (-11.431, 1.0, 1.66547),
        (24.993, 0.55, None),
        (15.528, 2.2, 1.80518),  # 10
        (-15.528, 0.7, 1.6968),
        (97.011, d12, None),
        (0.0, 2.1, None),
        (10.701, 2.7, 1.5145),
        (-15.856, 3.4, None),  # 15
        (8.53, 2.3, 1.48749),
        (-700.0, 0.7, 1.84666),
        (7.086, d18, None),
        (9.433, 2.5, 1.60602),
        (-51.188, d20, None),  # 20
        (0.0, 2.7, 1.51633),
        (0.0, d22, None),  # 22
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

"""Projection zoom lens for a liquid crystal projector, 12 elements, 48.508 to 62.24 mm, f/1.8 to 2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d13, d21, d25
    1: (17.86, 2.23, 17.76, 1.21, 11.2879),
    2: (10.0, 3.8, 14.48, 10.77, 11.2989),
    3: (2.15, 6.56, 9.51, 20.84, 11.2992),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (6.50264e-05, 6.06193e-07, 7.46606e-11, 7.71536e-14, -1.12405e-17),
    23: (-0.0128036, 5.09749e-07, 5.33821e-10, -6.16053e-13, 4.24068e-16),
}  # fmt: skip


def rows(d6, d11, d13, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (63.479, 4.0, 1.49171),  # 1
        (35.542, 23.71, None),
        (-151.084, 3.0, 1.51633),
        (56.459, 1.77, None),
        (55.368, 5.45, 1.80518),  # 5
        (83.102, d6, None),
        (81.106, 8.31, 1.7859),
        (-453.504, 27.49, None),
        (62.681, 9.26, 1.834),
        (-42.913, 1.8, 1.84665),  # 10
        (2155.8, d11, None),
        (-145.867, 1.7, 1.58144),
        (57.174, d13, None),
        (-44.352, 2.0, 1.6727),
        (199.293, 0.42, None),  # 15
        (270.11, 9.84, 1.7725),
        (-51.072, 5.18, None),
        (-36.882, 2.6, 1.68893),
        (-45.325, 3.64, None),
        (433.887, 9.16, 1.6968),  # 20
        (-91.944, d21, None),
        (90.765, 10.49, 1.49171),
        (-232.974, 14.0, None),
        (0.0, 45.0, 1.51633),
        (0.0, d25, None),  # 25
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

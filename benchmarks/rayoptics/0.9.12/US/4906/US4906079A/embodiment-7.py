"""Zoom lens, 8 elements, 9.2703 to 26.19 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d10, d26
    1: (0.6, 0.8, 14.379, 2.493443),
    2: (7.783, 1.488, 6.509, 2.492875),
    3: (13.68, 0.8, 1.3, 2.493033),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, -0.00016225, -7.7431e-06, 6.8322e-07, -1.8974e-08),
}  # fmt: skip


def rows(d4, d8, d10, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (21.9151, 1.5, 1.84666),  # 1
        (16.0839, 0.36, None),
        (17.254, 4.8, 1.6968),
        (-3292.7723, d4, None),
        (164.4336, 0.9, 1.6968),  # 5
        (8.4875, 2.4, None),
        (-20.6943, 0.9, 1.6968),
        (29.0038, d8, None),
        (18.3911, 2.0, 1.84666),
        (-744.3524, d10, None),  # 10
        (0.0, 1.5, None),
        (11.1728, 4.0, 1.79952),
        (-15.9029, 0.2, None),
        (-11.6773, 1.3, 1.76182),
        (12.4752, 2.2149, None),  # 15
        (28.0903, 4.3, 1.6968),
        (-11.4342, 1.0, None),
        (0.0, 0.5, 1.51633),
        (0.0, 7.9, 1.51633),
        (0.0, 1.0, 1.51633),  # 20
        (0.0, 5.1, 1.54771),
        (0.0, 0.9, None),
        (0.0, 0.7, 1.51633),
        (0.0, 0.31, None),
        (0.0, 0.6, 1.48749),  # 25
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

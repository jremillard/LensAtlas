"""Zoom lens, 8 elements, 100 to 188.9 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12, d16
    1: (44.65, 37.12, 28.275093),
    2: (24.72, 25.67, 59.639874),
    3: (2.22, 24.36, 83.406008),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 2.807e-07, 1.084e-10, 1.499e-14, 8.132e-18),
    11: (0.0, -8.093e-08, -9.622e-11, -2.517e-14, 9.869e-16),
    14: (0.0, 6.544e-08, 1.41e-10, -1.246e-13, -2.454e-21),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-1131.44, 4.72, 1.744),  # 1
        (56.3, 4.14, None),
        (55.18, 10.89, 1.72825),
        (129.37, d4, None),
        (60.65, 9.0, 1.51633),  # 5
        (-203.85, 0.42, None),
        (44.05, 8.07, 1.51633),
        (391.18, 2.1, None),
        (-174.84, 11.66, 1.80518),
        (45.49, 2.97, None),  # 10
        (112.71, 5.7, 1.72825),
        (-106.08, d12, None),
        (-81.5, 10.26, 1.58347),
        (-49.51, 10.87, None),
        (-36.37, 4.17, 1.60311),  # 15
        (-212.41, d16, None),  # 16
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

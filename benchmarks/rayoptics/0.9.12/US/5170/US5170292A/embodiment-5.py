"""Zoom lens, 13 elements, 28.5 to 82 mm, f/4.6 to 6.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d23, d27
    1: (2.52, 4.77, 14.6, 8.803994),
    2: (10.0, 3.82, 6.44, 29.523536),
    3: (19.54, 0.99, 0.5, 62.780198),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 9.8562e-07, -6.5878e-09, 2.7811e-11, -4.6423e-14),
    26: (0.0, 1.0918e-05, -4.2825e-08, 3.7441e-10, -5.8331e-13),
}  # fmt: skip


def rows(d6, d13, d23, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (82.514, 1.6, 1.834),  # 1
        (27.093, 10.569, None),
        (555.84, 4.124, 1.72),
        (-970.818, 0.2, None),
        (38.56, 7.75, 1.603),  # 5
        (-61.507, d6, None),
        (-39.329, 1.45, 1.81554),
        (19.5737, 0.85, None),
        (26.4526, 4.25, 1.80518),
        (-78.486, 5.625, None),  # 10
        (54.39, 2.15, 1.6968),
        (-572.95, 1.1, None),
        (0.0, d13, None),
        (-206.5, 1.25, 1.834),
        (24.083, 0.2, None),  # 15
        (26.672, 4.85, 1.51728),
        (-18.615, 0.2, None),
        (573.927, 3.25, 1.734),
        (-34.048, 1.383, None),
        (-18.21, 1.25, 1.7847),  # 20
        (-60.842, 0.354, None),
        (-122.199, 4.0, 1.617),
        (-19.7385, d23, None),
        (-30.183, 3.55, 1.84666),
        (-19.8169, 2.45, None),  # 25
        (-17.16, 1.55, 1.726),
        (84.486, d27, None),  # 27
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

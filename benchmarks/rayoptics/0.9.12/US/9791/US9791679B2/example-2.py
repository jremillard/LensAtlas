"""Projection zoom lens, 16 elements, 15 to 19.5 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.75  # no value depends on it

POSITIONS = {  # d6, d8, d11, d13, d15, d16, d19, d22, d27
    1: (8.991, 5.1874, 77.917, 2.0, 14.948, 3.676, 7.159, 3.269, 1.6),
    2: (8.991, 5.1874, 46.127, 11.294, 27.169, 1.5, 2.078, 3.112, 19.289),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 5.5846e-06, -3.7134e-09, 3.2427e-12, -1.6355e-15, 4.844e-19),
    3: (0.0, -6.0973e-06, 3.2008e-09, 2.1023e-12, -7.6396e-15, 5.3378e-18),
    8: (0.0, -5.9828e-07, 2.0009e-10, 5.5788e-13, -2.3927e-15, 2.368e-18),
}  # fmt: skip


def rows(d6, d8, d11, d13, d15, d16, d19, d22, d27):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (244.623, 4.3, 1.651),  # 1
        (47.632, 12.98, None),
        (77.905, 2.6, 1.7725),
        (29.1, 13.91, None),
        (-50.549, 2.0, 1.497),  # 5
        (77.784, d6, None),
        (377.212, 2.0, 1.744),
        (120.969, d8, None),
        (107.756, 2.3, 1.92286),
        (60.874, 12.0, 1.72047),  # 10
        (-62.683, d11, None),
        (59.671, 5.0, 1.48749),
        (170.902, d13, None),
        (92.491, 4.0, 1.8081),
        (920.325, d15, None),  # 15
        (0.0, d16, None),
        (206.783, 3.9, 1.51633),
        (-47.474, 1.3, 1.90366),
        (-103.642, d19, None),
        (608.587, 1.2, 1.90366),  # 20
        (26.697, 6.2, 1.51633),
        (-48.214, d22, None),
        (-27.024, 1.3, 1.90366),
        (70.919, 5.7, 1.53775),
        (-53.515, 1.0, None),  # 25
        (175.815, 8.4, 1.497),
        (-31.348, d27, None),
        (116.02, 5.0, 1.92286),
        (-169.373, 3.4, None),
        (0.0, 36.0, 1.51633),  # 30
        (0.0, 2.0, None),
        (0.0, 18.0, 1.80518),
        (0.0, 6.32, None),  # 33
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
print(json.dumps(out))

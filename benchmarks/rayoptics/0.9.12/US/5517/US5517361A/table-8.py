"""Zoom lens, 13 elements, 16.4 to 27.3 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.82  # no value depends on it

POSITIONS = {  # d6, d11, d15, d24
    1: (18.553, 6.281, 7.721, 39.789),
    2: (4.145, 11.087, 2.916, 47.797),
    3: (0.916, 13.115, 0.888, 51.178),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 4.178e-06, 3.656e-10, -9.816e-13, 2.197e-15),
}  # fmt: skip


def rows(d6, d11, d15, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (56.83, 2.5, 1.79668),  # 1
        (22.588, 13.0, None),
        (203.139, 2.0, 1.84042),
        (29.159, 14.2, None),
        (29.712, 3.5, 1.80458),  # 5
        (37.859, d6, None),
        (35.294, 1.3, 1.80384),
        (16.316, 4.0, 1.48749),
        (160.741, 0.2, None),
        (35.749, 3.0, 1.60342),  # 10
        (-53.604, d11, None),
        (0.0, 2.0, None),
        (-30.014, 2.5, 1.69911),
        (-12.979, 1.5, 1.64),
        (141.312, d15, None),  # 15
        (29.674, 3.5, 1.51823),
        (-229.981, 0.1, None),
        (92.266, 2.0, 1.79504),
        (28.825, 2.5, None),
        (-150.071, 3.0, 1.603),  # 20
        (-34.756, 0.1, None),
        (205.091, 8.0, 1.67025),
        (-15.837, 1.8, 1.86074),
        (-34.904, d24, None),  # 24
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

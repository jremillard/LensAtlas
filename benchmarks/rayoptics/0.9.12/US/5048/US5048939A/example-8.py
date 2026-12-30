"""Zoom lens, 11 elements, 8.8 to 48.4 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.44  # no value depends on it

POSITIONS = {  # d5, d10, d12, d15, d21, d23
    1: (1.2, 13.31, 5.94, 2.84, 9.02, 4.078112),
    2: (14.13, 2.52, 3.8, 2.58, 9.28, 4.074037),
    3: (16.07, 3.39, 1.0, 2.28, 9.58, 4.054351),
    4: (1.2, 13.31, 5.94, 2.82, 9.04, 4.078139),
    5: (14.13, 2.52, 3.8, 2.31, 9.55, 4.08669),
    6: (16.07, 3.39, 1.0, 1.72, 10.14, 4.087373),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.7565, -4.3097e-05, 2.7697e-07, 1.6271e-09, -2.3119e-11),
    21: (-418.0, 0.00030423, 4.6912e-06, -1.6911e-07, 2.9879e-09),
}  # fmt: skip


def rows(d5, d10, d12, d15, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (50.12, 0.9, 1.8467),  # 1
        (29.79, 6.66, 1.5891),
        (-92.66, 0.2, None),
        (21.46, 3.36, 1.5891),
        (43.46, d5, None),  # 5
        (41.31, 0.85, 1.7432),
        (11.63, 2.98, None),
        (-18.81, 0.85, 1.7432),
        (13.91, 2.25, 1.8467),
        (92.72, d10, None),  # 10
        (-12.07, 0.85, 1.7352),
        (-50.7, d12, None),
        (11.27, 3.78, 1.5891),
        (0.0, 0.8, None),
        (0.0, d15, None),  # 15
        (13.37, 3.23, 1.6968),
        (552.2, 0.2, None),
        (162.8, 0.85, 1.8052),
        (10.53, 0.77, None),
        (9.645, 2.79, 1.6584),  # 20
        (-300.1, d21, None),
        (0.0, 2.76, 1.5231),
        (0.0, d23, None),  # 23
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

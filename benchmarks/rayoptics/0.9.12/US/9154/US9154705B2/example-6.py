"""Zoom lens, 16 elements, 4.61 to 99.52 mm, f/3.47 to 5.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.23  # no value depends on it

POSITIONS = {  # d6, d14, d23, d25, d27
    1: (0.8, 41.09, 5.49, 2.81, 6.11),
    2: (44.49, 11.96, 19.65, 4.3, 4.55),
    3: (70.96, 2.0, 18.38, 16.5, 2.64),
    4: (19.5, 20.03, 12.13, 4.03, 5.62),
    5: (61.22, 7.79, 22.96, 8.07, 2.37),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.0, -3.12515e-07, 6.88464e-09, 0.0),
    10: (0.0, 4.8109e-06, 3.0724e-07, 0.0),
    16: (0.0, -0.000107188, -5.71821e-07, -1.77164e-08),
    17: (0.0, 6.75659e-05, -6.82365e-07, -6.1027e-09),
    26: (0.0, -0.000110886, 0.0, 0.0),
    27: (0.0, 0.000180535, 1.72193e-07, 0.0),
}  # fmt: skip


def rows(d6, d14, d23, d25, d27):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (127.38, 1.4, 1.83481),  # 1
        (48.58, 0.01, 1.56384),
        (48.58, 6.34, 1.497),
        (-289.655, 0.25, None),
        (45.923, 5.24, 1.497),  # 5
        (379.192, d6, None),
        (87.031, 0.8, 1.883),
        (10.488, 4.69, None),
        (-17.936, 0.8, 1.74156),
        (48.262, 0.64, None),  # 10
        (23.67, 2.79, 1.92286),
        (-56.408, 0.01, 1.56384),
        (-56.408, 0.75, 1.83481),
        (56.408, d14, None),
        (0.0, 0.3, None),  # 15
        (9.997, 3.0, 1.58233),
        (-34.748, 0.89, None),
        (16.634, 1.8, 1.51633),
        (157.604, 0.01, 1.56384),
        (157.604, 0.75, 1.90366),  # 20
        (9.199, 1.5, None),
        (19.201, 1.9, 1.497),
        (-25.214, d23, None),
        (-28.386, 0.8, 1.51633),
        (12.361, d25, None),  # 25
        (35.139, 3.5, 1.53071),
        (-10.639, d27, None),
        (0.0, 0.3, 1.51633),
        (0.0, 0.53, None),
        (0.0, 0.5, 1.51633),  # 30
        (0.0, 0.53, None),  # 31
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))

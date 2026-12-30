"""Zoom lens, 15 elements, 12.42 to 69.46 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.62  # no value depends on it

POSITIONS = {  # d5, d10, d12, d32
    1: (0.78, 28.387, 2.842, 6.537653),
    2: (17.167, 8.731, 6.112, 6.537109),
    3: (26.562, 4.199, 1.248, 6.538157),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    4: (-0.2996, 1.7479e-06, -1.049e-08, 5.2281e-11, -1.1883e-13, 1.3471e-16, -8.4657e-20, 5.2212e-23),
    19: (-0.1208, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d10, d12, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (175.465, 1.5, 1.78472),  # 1
        (47.104, 8.7, 1.62299),
        (-116.54, 0.1, None),
        (32.454, 7.0, 1.49216),
        (154.1182, d5, None),  # 5
        (97.862, 1.0, 1.6968),
        (15.26, 4.5, None),
        (-21.833, 1.0, 1.7725),
        (20.759, 4.5, 1.84666),
        (-299.975, d10, None),  # 10
        (-25.747, 1.5, 1.49216),
        (567.2072, d12, None),
        (-183.0, 3.0, 1.62041),
        (-34.708, 0.1, None),
        (197.059, 4.0, 1.617),  # 15
        (-47.202, 4.0, None),
        (150.0626, 3.54, 1.49216),
        (-93.0622, 0.1, None),
        (16.0266, 6.5, 1.49216),
        (0.0, 1.04, None),  # 20
        (-242.654, 2.09, 1.84666),
        (28.103, 6.36, None),
        (28.457, 2.8, 1.8061),
        (56.333, 1.78, None),
        (16.743, 2.0, 1.80518),  # 25
        (10.169, 9.0, None),
        (15.319, 5.0, 1.617),
        (-141.112, 0.26, None),
        (0.0, 3.1, 1.51633),
        (0.0, 0.05, None),  # 30
        (0.0, 3.4, 1.45875),
        (0.0, d32, None),  # 32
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

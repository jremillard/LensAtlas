"""Projection lens with small lateral color for a small panel, 31.5-39.6 mm, F/2.83-3.1, table 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.6  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d17, d26
    1: (7299.7, 15.384, 23.057, 0.821),
    2: (7297.7, 3.56, 35.282, 0.838),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -1.5185e-06, 7.3691e-09, 4.7636e-12, -1.2584e-14, -2.4856e-17, 4.8059e-20),
    2: (-0.63815, -1.2508e-06, 6.384e-09, 4.7562e-11, 1.4176e-14, -4.9901e-16, 8.3998e-19),
    10: (0.0, -1.5142e-05, -4.4556e-08, -3.0808e-11, -6.7076e-14, 5.5962e-16, -1.1087e-17),
    11: (0.0, -2.0551e-05, -6.2752e-08, -8.1184e-11, -4.5191e-13, -2.5842e-15, -8.2754e-18),
    13: (-0.15056, 3.9089e-06, 3.9114e-08, 5.7323e-10, -1.5401e-11, 1.1304e-13, -2.6062e-16),
    14: (0.0, 3.0798e-06, 4.7174e-08, -1.8457e-10, -6.3064e-13, 8.2234e-15, -1.6018e-17),
    21: (-1.152, -7.1191e-07, -9.7735e-10, -3.5332e-13, -2.1057e-14, -1.2971e-17, -1.13e-19),
    22: (0.0, 5.3521e-06, -8.8466e-09, 1.2274e-11, -4.4594e-15, -1.7331e-16, 1.283e-19),
}  # fmt: skip


def rows(d6, d17, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (53.1466, 4.0, 1.49174),  # 1
        (26.9064, 9.56217, None),
        (-114.9651, 4.5, 1.7859),
        (-43.7399, 2.5, 1.497),
        (39.0015, 3.0, None),  # 5
        (0.0, d6, None),
        (200.0861, 2.0, 1.78472),
        (36.6439, 5.0, 1.834),
        (-120.4751, 0.5, None),
        (17.7399, 5.0, 1.49174),  # 10
        (16.1139, 9.31913, None),
        (0.0, 18.2044, None),
        (-16.4549, 5.0, 1.49174),
        (-19.8793, 0.5, None),
        (99.1823, 8.5, 1.6968),  # 15
        (-29.375, 2.0, 1.72825),
        (-55.2706, d17, None),
        (-62.8452, 2.5, 1.72825),
        (93.0148, 5.0, 1.713),
        (-1264.5589, 0.5, None),  # 20
        (35.6906, 10.0, 1.49174),
        (-97.5062, 7.0, None),
        (0.0, 25.0, 1.5168),
        (0.0, 2.0, None),
        (0.0, 2.74, 1.45846),  # 25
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))

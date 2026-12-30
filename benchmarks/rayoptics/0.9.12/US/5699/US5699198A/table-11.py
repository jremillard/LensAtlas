"""Zoom lens, 14 elements, 36 to 131.001 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d18, d25
    1: (2.639, 18.243, 14.932, 42.712),
    2: (17.599, 10.076, 12.214, 55.151),
    3: (29.195, 2.206, 11.088, 62.95),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -2.147e-06, -2.368e-08, 1.275e-10, -4.418e-13),
}  # fmt: skip


def rows(d5, d12, d18, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (130.884, 1.4, 1.80518),  # 1
        (58.027, 9.7, 1.5186),
        (-157.126, 0.1, None),
        (39.031, 5.5, 1.6172),
        (91.293, d5, None),  # 5
        (72.574, 1.5, 1.77279),
        (14.85, 5.5, None),
        (-25.147, 2.7, 1.80518),
        (-18.882, 1.2, 1.7481),
        (70.764, 0.5, None),  # 10
        (38.956, 2.5, 1.86074),
        (731.283, d12, None),
        (0.0, 1.3, None),
        (158.779, 2.5, 1.61272),
        (-66.107, 0.1, None),  # 15
        (26.962, 6.0, 1.5168),
        (-25.683, 1.5, 1.80384),
        (-11035.229, d18, None),
        (36.87, 4.5, 1.5186),
        (-39.884, 3.0, None),  # 20
        (233.745, 1.5, 1.79668),
        (17.542, 6.0, 1.61266),
        (-72.148, 3.0, None),
        (-17.423, 1.5, 1.80384),
        (-32.268, d25, None),  # 25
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

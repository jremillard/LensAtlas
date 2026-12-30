"""Zoom lens, 11 elements, 39.7 to 101 mm, f/4.66 to 6.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d19, d23
    1: (3.689, 18.101, 10.28138),
    2: (10.743, 9.229, 29.95132),
    3: (15.773, 2.637, 60.2844),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    21: (0.0, -3.0556e-08, -6.2359e-09, -3.4506e-11, 7.3479e-14),
}  # fmt: skip


def rows(d6, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (349.6816, 1.5, 1.834),  # 1
        (33.1266, 1.1, None),
        (40.4902, 3.48, 1.617),
        (265.0133, 0.2, None),
        (29.1601, 5.2, 1.51633),  # 5
        (-98.4163, d6, None),
        (-33.5563, 1.3, 1.7725),
        (21.4788, 0.8, None),
        (29.3344, 2.51, 1.80518),
        (-202.5157, 9.8233, None),  # 10
        (0.0, 1.9126, None),
        (-140.9364, 2.8, 1.62004),
        (-29.7929, 0.1, None),
        (26.338, 4.0, 1.58904),
        (-26.3893, 1.15, None),  # 15
        (-20.339, 1.618, 1.74),
        (27.7863, 2.362, None),
        (58.0692, 3.29, 1.56873),
        (-19.7462, d19, None),
        (-33.4189, 3.297, 1.78472),  # 20
        (-18.2086, 1.5068, None),
        (-17.1355, 1.6, 1.7725),
        (125.4196, d23, None),  # 23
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

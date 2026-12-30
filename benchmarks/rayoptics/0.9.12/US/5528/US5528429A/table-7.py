"""Zoom lens, 6 elements, 39.1 to 116.4 mm, f/3.62 to 10.39. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d13
    1: (1.5, 13.749, 9.136625),
    2: (6.497, 8.752, 22.12481),
    3: (13.175, 2.074, 72.223045),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    5: (0.0, 0.0, -9.6293e-05, 0.0, -1.079e-06, 0.0, 6.6237e-10, 0.0, 6.2309e-11, 0.0, -1.5821e-12, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, 0.0, -8.5071e-05, 0.0, -1.7248e-06, 0.0, 2.3658e-08, 0.0, -2.1055e-10, 0.0, -1.6128e-12, 0.0, 6.5829e-16, 0.0, 5.8947e-17),
    10: (0.0, -0.00048004, 0.00024423, -4.1952e-05, 4.4991e-06, 7.8986e-08, -4.4782e-08, -4.2511e-10, 3.3847e-10, 7.9128e-12, -2.036e-12, 6.0303e-16, 6.4064e-16, 1.0109e-16, 1.1619e-17),
    11: (0.0, -0.00044519, 0.00013367, -1.1881e-05, -2.5451e-07, 4.0874e-08, 4.2209e-08, -6.8161e-09, 1.1361e-10, 3.0611e-11, -1.429e-12, -1.5678e-15, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-17.326, 1.5, 1.834),  # 1
        (-32.356, 1.0, None),
        (-84.42, 2.0, 1.5168),
        (-18.39, d4, None),
        (19.799, 2.5, 1.84666),  # 5
        (17.489, 4.67, None),
        (109.536, 4.9, 1.51728),
        (-17.288, 2.2, None),
        (0.0, d9, None),
        (-44.226, 2.5, 1.5834),  # 10
        (-23.061, 3.96, None),
        (-12.62, 1.0, 1.801),
        (-101.086, d13, None),  # 13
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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

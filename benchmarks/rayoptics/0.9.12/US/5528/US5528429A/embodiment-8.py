"""Zoom lens, 6 elements, 39.3 to 102.1 mm, f/3.62 to 7.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d13
    1: (1.5, 13.751, 7.651603),
    2: (6.537, 8.714, 18.560649),
    3: (13.177, 2.074, 50.544065),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (0.0, 0.0, 7.1231e-08, 0.0, 5.2195e-08, 0.0, -2.5359e-10, 0.0, -3.9813e-13, 0.0, 1.7476e-15, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, 0.0, 3.5042e-06, 0.0, 2.3103e-08, 0.0, -6.778e-10, 0.0, -1.555e-12, 0.0, 7.4233e-14, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, 0.0, -0.00012239, 0.0, -9.0107e-07, 0.0, 1.1554e-09, 0.0, 6.44e-11, 0.0, -1.5674e-12, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, 0.0, -0.00010076, 0.0, -1.4758e-06, 0.0, 2.4553e-08, 0.0, -2.0994e-10, 0.0, -1.6222e-12, 0.0, 6.5829e-16, 5.8947e-17, 0.0),
    10: (0.0, -0.00042559, 0.00024016, -4.1374e-05, 4.4519e-06, 7.3797e-08, -4.4807e-08, -4.2511e-10, 3.4232e-10, 7.9128e-12, -1.9916e-12, 6.0303e-16, 6.4064e-16, 1.0109e-16, 1.1619e-17),
    11: (0.0, -0.00040645, 0.00013873, -1.2074e-05, -2.4438e-07, 3.9639e-08, 4.041e-08, -6.6676e-09, 1.1883e-10, 3.0611e-11, -1.3772e-12, -1.5678e-15, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-32.0, 1.5, 1.80741),  # 1
        (-41.366, 0.5, None),
        (22.628, 2.0, 1.51728),
        (126.263, d4, None),
        (19.795, 2.5, 1.84506),  # 5
        (14.388, 4.799, None),
        (-503.89, 4.9, 1.52307),
        (-13.707, 2.2, None),
        (0.0, d9, None),
        (-20.339, 2.758, 1.5834),  # 10
        (-21.454, 1.791, None),
        (-15.248, 1.0, 1.618),
        (-797.932, d13, None),  # 13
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

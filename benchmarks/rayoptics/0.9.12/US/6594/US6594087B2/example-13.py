"""Zoom lens, 20 elements, 7.27699 to 74.69868 mm, f/2.8 to 3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.36  # no value depends on it

POSITIONS = {  # d6, d15, d18, d23, d26, d31, d38
    1: (1.0, 56.72043, 20.38443, 0.86734, 7.49819, 5.5319, -0.000100993),
    2: (12.32463, 27.00532, 13.68554, 3.00362, 8.31394, 9.2915, 2.52071e-05),
    3: (29.12057, 13.69308, 10.29674, 6.2038, 5.77953, 11.9867, -6.95267e-05),
    4: (47.14255, 7.48255, 7.22603, 8.91257, 5.09499, 13.0225, 6.36555e-05),
    5: (58.02772, 2.5, 1.55935, 14.79711, 5.49059, 12.4263, 1.53018e-05),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 9.2934e-06, -4.3005e-09, -6.0577e-11),
    19: (0.0, -1.5515e-05, -1.5901e-09, -1.9683e-10),
    27: (0.0, -1.7557e-05, -2.2661e-09, 1.2023e-10),
}  # fmt: skip


def rows(d6, d15, d18, d23, d26, d31, d38):
    """Surfaces 1 to 38: radius (0 is flat), thickness, index."""
    return [
        (128.1845, 2.6, 1.84666),  # 1
        (77.8836, 0.1422, None),
        (79.5351, 8.7726, 1.60311),
        (176000.0, 0.2, None),
        (60.5207, 7.8199, 1.497),  # 5
        (225.3888, d6, None),
        (87.0813, 1.5, 1.7725),
        (15.7852, 8.9335, None),
        (-28.4093, 1.3643, 1.7725),
        (61.5066, 2.4804, None),  # 10
        (-48.6469, 0.2, 1.53508),
        (-200.0, 1.2, 1.6935),
        (96.2114, 0.2, None),
        (68.6685, 6.7199, 1.68893),
        (-32.742, d15, None),  # 15
        (0.0, 0.4, None),
        (312.4731, 0.9972, 1.60342),
        (-144.3938, d18, None),
        (18.9253, 3.6985, 1.497),
        (-10540000.0, 0.1774, None),  # 20
        (58.8544, 1.1208, 1.7725),
        (15.9897, 4.9136, 1.497),
        (-68.6413, d23, None),
        (-73.7867, 0.9, 1.51633),
        (17.0943, 1.8262, 1.84666),  # 25
        (22.4714, d26, None),
        (37.0884, 4.8733, 1.497),
        (-23.1086, 0.15, None),
        (-909.2556, 3.3951, 1.497),
        (-18.531, 1.0265, 1.84666),  # 30
        (-50.0749, d31, None),
        (0.0, 16.0, 1.51633),
        (0.0, 1.0, None),
        (0.0, 2.6, 1.54771),
        (0.0, 1.0, None),  # 35
        (0.0, 0.75, 1.51633),
        (0.0, 1.24, None),
        (0.0, d38, None),  # 38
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

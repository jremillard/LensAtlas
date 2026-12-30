"""Zoom lens, 14 elements, 20.5 to 34 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d11, d13, d17, d26
    1: (19.41514, 3.64652, 1.3, 11.2996, 38.049116),
    2: (12.67603, 8.11874, 3.56689, 9.03271, 40.316044),
    3: (7.0032, 11.05741, 6.30106, 6.29854, 43.050253),
    4: (1.42703, 12.60499, 10.32964, 2.26996, 47.07892),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 3.9675e-06, 7.7738e-09, -1.2284e-11, 1.8402e-14),
}  # fmt: skip


def rows(d8, d11, d13, d17, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (45.0946, 2.5, 1.77279),  # 1
        (18.5508, 12.8994, None),
        (-69.9954, 2.0, 1.78797),
        (52.6057, 3.083, None),
        (-206.1849, 3.0425, 1.75692),  # 5
        (-68.5671, 0.2, None),
        (38.2998, 5.479, 1.75692),
        (71.0594, d8, None),
        (49.2052, 1.2, 1.71736),
        (25.8105, 5.394, 1.5186),  # 10
        (-60.9739, d11, None),
        (50.6519, 2.8567, 1.713),
        (834.2608, d13, None),
        (0.0, 2.0, None),
        (-42.6372, 1.2, 1.7481),  # 15
        (34.134, 2.7374, 1.80518),
        (131.5213, d17, None),
        (63.4331, 3.8965, 1.65844),
        (-58.1149, 1.5, None),
        (55.4961, 2.0, 1.7847),  # 20
        (28.4509, 2.2469, None),
        (140.8853, 2.8147, 1.79668),
        (-161.0326, 0.2, None),
        (111.3437, 6.3885, 1.6228),
        (-24.7081, 1.7, 1.86074),  # 25
        (-66.6294, d26, None),  # 26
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
print(json.dumps(out))

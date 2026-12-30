"""Zoom lens, 5 elements, 36 to 68 mm, f/4.6 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (17.703, 8.55, 35.606789),
    2: (8.323, 17.888, 35.61468),
    3: (1.5, 30.717, 35.630792),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 1.7731e-05, -1.0982e-07, 1.1929e-09, -4.0535e-12, 1.2135e-14),
    3: (0.0, -8.2529e-05, 2.7813e-08, -3.1102e-09, -1.3616e-11, 9.5625e-15),
    4: (0.0, -8.4387e-05, 2.1176e-07, -7.4734e-09, 5.8122e-11, -2.2717e-13),
    6: (0.0, -7.0369e-06, -3.5083e-08, 4.9031e-10, -3.8404e-12, 2.3192e-14),
    8: (0.0, 6.8624e-05, 6.3897e-08, -5.3458e-09, -5.4137e-13, -1.6173e-13),
    9: (0.0, 0.00014204, 3.2873e-07, 2.0931e-09, -1.6561e-11, -4.0395e-13),
    10: (0.0, -3.0712e-06, 2.0768e-08, -5.8742e-11, -4.3198e-13, 1.8586e-15),
    11: (0.0, -1.7476e-07, -2.9334e-08, 1.5554e-10, 1.2142e-12, -1.1719e-14),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (109.565, 1.507, 1.765),  # 1
        (17.607, 4.515, None),
        (41.31, 4.302, 1.7552),
        (82.31, d4, None),
        (0.0, 3.0, None),  # 5
        (14.278, 6.011, 1.5817),
        (-221.823, 4.267, None),
        (-68.015, 2.594, 1.84666),
        (875.021, d9, None),
        (34.758, 2.0, 1.7552),  # 10
        (29.194, d11, None),  # 11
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

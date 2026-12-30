"""Zoom lens, 7 elements, 28.97 to 96.6 mm, f/5.8 to 12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d15
    1: (4.23, 10.09, 6.595599),
    2: (10.14, 4.56, 24.57435),
    3: (17.02, 1.13, 48.87975),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -0.00010208, 1.1125e-06, -4.9781e-08, 8.142e-10),
    12: (0.0, 6.8458e-05, -9.4152e-07, 1.4932e-08, -2.8325e-11),
    13: (0.0, -1.525e-05, -9.532e-07, 8.6745e-09, 0.0),
}  # fmt: skip


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-34.4901, 1.6905, 1.84666),  # 1
        (-62.8039, 0.7166, None),
        (22.3757, 2.8629, 1.51633),
        (-129.3448, d4, None),
        (0.0, 1.3, None),  # 5
        (-11.6081, 3.6275, 1.741),
        (-27.7487, 0.1, None),
        (36.7975, 2.9192, 1.51633),
        (-21.8415, 0.3602, None),
        (-55.1703, 1.9131, 1.58313),  # 10
        (-14.931, d11, None),
        (-25.8923, 2.6158, 1.5753),
        (-22.5722, 2.8194, None),
        (-11.8128, 1.4379, 1.79952),
        (-158.17, d15, None),  # 15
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

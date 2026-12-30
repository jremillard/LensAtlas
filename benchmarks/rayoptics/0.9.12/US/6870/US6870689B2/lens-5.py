"""Zoom projection lens, 10 elements, 26 to 32.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d8, d14, d18, d22
    1: (13.05, 11.31, 1.0, 32.95, 0.009314),
    2: (11.68, 7.35, 4.01, 35.27, -0.002156),
    3: (10.95, 3.26, 7.21, 36.89, -0.000118),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 8.1882e-06, -2.868e-08, 4.9391e-11, -2.5052e-14),
    4: (0.0, 5.2263e-06, -2.7242e-08, -4.8568e-11, 1.4544e-13),
    15: (0.0, -5.9351e-06, -6.2041e-08, 1.0272e-10, -4.0181e-12),
    16: (0.0, -2.1016e-06, -4.0598e-08, -4.0886e-10, -1.4094e-12),
}  # fmt: skip


def rows(d6, d8, d14, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (67.483, 2.67, 1.78971),  # 1
        (105.966, 0.2, None),
        (71.917, 1.8, 1.73201),
        (21.604, 7.19, None),
        (1354.856, 1.2, 1.61495),  # 5
        (29.31, d6, None),
        (65.153, 3.61, 1.83874),
        (-519.371, d8, None),
        (37.524, 5.59, 1.81031),
        (-149.833, 9.1, None),  # 10
        (-32.108, 1.2, 1.76785),
        (33.36, 6.22, None),
        (79.398, 5.0, 1.77582),
        (-28.776, d14, None),
        (29.911, 4.28, 1.74651),  # 15
        (29590.411, 0.54, None),
        (316.781, 1.2, 1.70386),
        (22.003, d18, None),
        (32.0, 14.0, 1.51852),
        (-110.0, 4.88, None),  # 20
        (0.0, 3.0, 1.48897),
        (0.0, d22, None),  # 22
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

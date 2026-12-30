"""Zoom lens, 20 elements, 10 to 170 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 19
EPD = 0.5  # no value depends on it

POSITIONS = {  # d8, d15, d18, d38
    1: (1.06, 109.81, 1.5, 10.0109),
    2: (31.49, 76.48, 4.39, 10.015096),
    3: (72.53, 30.19, 9.64, 10.013927),
    4: (95.4, 6.68, 10.28, 10.010873),
    5: (107.29, 2.08, 3.0, 10.004274),
}

ASPHERES = {  # surface: K, A8, A10
    15: (0.0, 1.034e-11, -3.98e-14),
}  # fmt: skip


def rows(d8, d15, d18, d38):
    """Surfaces 1 to 38: radius (0 is flat), thickness, index."""
    return [
        (878.09, 2.5, 1.81265),  # 1
        (197.5, 7.33, None),
        (1079.4, 9.55, 1.43496),
        (-259.01, 0.15, None),
        (152.27, 14.44, 1.49845),  # 5
        (-374.62, 0.15, None),
        (106.12, 6.47, 1.69979),
        (181.12, d8, None),
        (62.4, 1.0, 1.88814),
        (28.87, 6.99, None),  # 10
        (-133.04, 0.8, 1.80811),
        (-362.12, 4.31, None),
        (-35.76, 0.8, 1.77621),
        (32.31, 6.57, 1.85501),
        (-198.2, d15, None),  # 15
        (-45.72, 0.9, 1.77621),
        (34.09, 4.66, 1.81265),
        (1107.18, d18, None),
        (0.0, 3.0, None),
        (-245.1, 3.82, 1.72794),  # 20
        (-58.56, 0.1, None),
        (72.48, 8.08, 1.48915),
        (-30.74, 1.4, 1.83932),
        (-169.98, 0.1, None),
        (57.84, 5.33, 1.48915),  # 25
        (3334.59, 19.36, None),
        (3092.49, 4.84, 1.48915),
        (-75.38, 0.15, None),
        (-1677.98, 1.15, 1.83932),
        (38.96, 7.85, 1.48915),  # 30
        (-69.6, 0.15, None),
        (91.81, 6.86, 1.51314),
        (-49.43, 1.4, 1.83932),
        (-96.69, 0.15, None),
        (46.6, 4.59, 1.48915),  # 35
        (119.0, 3.4, None),
        (0.0, 55.5, 1.51825),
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
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^2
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

"""Zoom lens, 8 elements, 4.06 to 15.94 mm, f/3.17 to 6.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.2  # no value depends on it

POSITIONS = {  # d8, d14, d20
    1: (24.74, 3.02, 0.892976),
    2: (4.62, 10.16, 0.891768),
    3: (1.21, 14.91, 0.889726),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (93.8032, 4.58085e-05, 2.19306e-07, 0.0, 0.0),
    10: (-2.05423, 0.00095326, 2.0588e-05, 3.08708e-06, 1.1293e-09),
    11: (30.9419, 0.000523315, 6.73795e-05, -1.37951e-07, 2.14543e-07),
    17: (-524721.0, -0.00134953, 7.75565e-06, 2.40415e-06, 6.8285e-08),
    18: (-3.8627, -0.0011549, -1.03846e-05, 2.39892e-06, 6.30842e-08),
}  # fmt: skip


def rows(d8, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (34.663, 1.5, 1.883),  # 1
        (16.618, 5.5, None),
        (0.0, 19.0, 1.7725),
        (0.0, 0.3, None),
        (85.947, 1.15, 1.85961),  # 5
        (8.236, 1.66, None),
        (10.88, 2.5, 1.84666),
        (30.932, d8, None),
        (0.0, 0.5, None),
        (6.364, 2.0, 1.6935),  # 10
        (-64.751, 0.97, None),
        (6.317, 1.6, 1.6935),
        (74.67, 0.5, 1.80518),
        (3.606, d14, None),
        (-10773.414, 0.8, 1.5927),  # 15
        (22.665, 2.01, None),
        (-239.836, 2.0, 1.73077),
        (-8.195, 1.5, None),
        (0.0, 1.25, 1.51633),
        (0.0, d20, None),  # 20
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

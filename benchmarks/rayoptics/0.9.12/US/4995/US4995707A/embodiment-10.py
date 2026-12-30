"""Zoom lens, 6 elements, 9 to 45 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.45  # no value depends on it

POSITIONS = {  # d4, d6, d8, d13
    1: (3.243, 6.089, 32.358, 23.508918),
    2: (23.018, 6.968, 11.704, 23.509139),
    3: (35.638, 3.45, 2.601, 23.50905),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -0.00013336, 9.1871e-07, -1.2263e-08),
    7: (0.0, -2.463e-05, 6.2366e-07, -6.2821e-09),
    13: (0.0, 0.00013312, 4.018e-07, 1.9204e-08),
}  # fmt: skip


def rows(d4, d6, d8, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (36.1613, 2.0, 1.80518),  # 1
        (23.6799, 2.221, None),
        (25.5077, 9.2, 1.60729),
        (-181.6475, d4, None),
        (-23.269, 0.9996, 1.883),  # 5
        (14.686, d6, None),
        (-33.0589, 2.5031, 1.84666),
        (-16.2936, d8, None),
        (0.0, 11.8234, None),
        (40.4965, 0.9998, 1.84666),  # 10
        (15.7317, 0.5685, None),
        (11.282, 7.5639, 1.60311),
        (-19.6041, d13, None),  # 13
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

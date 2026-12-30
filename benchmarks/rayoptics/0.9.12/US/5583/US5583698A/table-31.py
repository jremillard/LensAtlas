"""Zoom lens, 10 elements, 4.042 to 40.024 mm, f/1.652 to 2.248. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.2  # no value depends on it

POSITIONS = {  # d5, d10, d12, d17, d20
    1: (0.7, 14.831, 4.319, 1.008, 2.005636),
    2: (10.234, 5.297, 1.822, 3.818, 2.003165),
    3: (12.877, 2.653, 3.884, 1.756, 2.005246),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 4.88936e-07, -1.46153e-08, 1.60152e-10, -6.67139e-13),
    3: (0.0, 3.58977e-07, -7.69727e-09, -3.72457e-11, 1.24283e-12),
    11: (-2.50876, -0.000221435, -1.79214e-05, 3.4799e-08, -4.10409e-09),
    12: (0.0, -8.1327e-05, -2.15024e-05, 1.94455e-07, -6.68018e-09),
    15: (-3.03824, 3.21978e-05, 1.1845e-05, -1.49227e-07, 5.35696e-09),
}  # fmt: skip


def rows(d5, d10, d12, d17, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (24.612, 1.0, 1.80518),  # 1
        (14.827, 5.5, 1.58913),
        (-96.133, 0.2, None),
        (13.939, 2.2, 1.60311),
        (22.703, d5, None),  # 5
        (16.854, 0.65, 1.7725),
        (4.449, 2.5, None),
        (-5.791, 0.74, 1.66547),
        (6.383, 2.0, 1.84666),
        (-1281.18, d10, None),  # 10
        (18.006, 1.75, 1.5145),
        (-33.908, d12, None),
        (-15.537, 0.6, 1.84666),
        (81.148, 1.95, 1.5145),
        (-10.534, 0.1, None),  # 15
        (18.573, 3.2, 1.48749),
        (-9.138, d17, None),
        (0.0, 12.0, 1.58913),
        (0.0, 3.7, 1.51633),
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

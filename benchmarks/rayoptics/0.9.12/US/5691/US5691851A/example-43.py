"""Zoom lens, 13 elements, 29 to 101.37 mm, f/3.42 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d12, d18, d24
    1: (9.3, 1.8, 2.98, 15.38, 6.813041),
    2: (5.88, 5.56, 2.45, 7.04, 26.63745),
    3: (1.74, 10.9, 0.8, 0.97, 59.44209),
}

ASPHERES = {  # surface: K, A4, A6
    18: (-0.3871, 1.348e-05, 3.546e-08),
}  # fmt: skip


def rows(d4, d9, d12, d18, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (-114.83, 1.3, 1.77249),  # 1
        (21.12, 3.3, None),
        (32.47, 2.5, 1.80518),
        (113.62, d4, None),
        (35.32, 1.0, 1.80518),  # 5
        (17.88, 3.1, 1.48749),
        (-697.99, 0.2, None),
        (22.07, 3.5, 1.48749),
        (-39.47, d9, None),
        (-23.11, 1.0, 1.71999),  # 10
        (17.0, 2.5, 1.68893),
        (-119.13, d12, None),
        (0.0, 1.1, None),
        (569.24, 1.5, 1.69894),
        (-65.51, 0.12, None),  # 15
        (90.69, 1.1, 1.84665),
        (22.61, 3.7, 1.58312),
        (-22.21, d18, None),
        (-135.4, 2.2, 1.80518),
        (-46.0, 1.58, None),  # 20
        (-70.09, 1.8, 1.77249),
        (337.46, 4.0, None),
        (-20.42, 1.5, 1.77249),
        (802.78, d24, None),  # 24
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

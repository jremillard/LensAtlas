"""Zoom lens, 11 elements, 8.9514 to 50.7 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.45  # no value depends on it

POSITIONS = {  # d5, d10, d12, d15, d21, d23
    1: (0.74, 12.43, 9.25, 4.07, 5.51, 8.222819),
    2: (15.37, 0.51, 6.52, 3.8, 5.78, 8.231959),
    3: (18.1, 2.35, 1.95, 3.4, 6.18, 8.25081),
    4: (0.74, 12.43, 9.25, 4.05, 5.53, 8.225419),
    5: (15.37, 0.51, 6.52, 3.53, 6.05, 8.248194),
    6: (18.1, 2.35, 1.95, 2.75, 6.83, 8.280827),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-17.642, -4.2365e-05, -5.5831e-07, 6.1776e-09, -5.2763e-11),
    21: (-0.7289, -2.1001e-05, 1.5507e-06, -1.1763e-07, 1.883e-09),
}  # fmt: skip


def rows(d5, d10, d12, d15, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (60.45, 0.95, 1.8467),  # 1
        (30.55, 5.12, 1.5891),
        (-96.98, 0.2, None),
        (25.33, 3.21, 1.5891),
        (70.01, d5, None),  # 5
        (23.69, 0.85, 1.7432),
        (10.5, 3.478, None),
        (-16.02, 0.85, 1.7432),
        (11.96, 2.42, 1.8467),
        (-1883.0, d10, None),  # 10
        (-16.14, 0.85, 1.7352),
        (-105.3, d12, None),
        (33.28, 2.48, 1.6968),
        (-21.28, 2.25, None),
        (0.0, d15, None),  # 15
        (20.16, 3.21, 1.5891),
        (-28.7, 0.3, None),
        (83.37, 0.9, 1.8052),
        (11.07, 1.61, None),
        (28.88, 3.0, 1.5891),  # 20
        (-19.75, d21, None),
        (0.0, 2.76, 1.5231),
        (0.0, d23, None),  # 23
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

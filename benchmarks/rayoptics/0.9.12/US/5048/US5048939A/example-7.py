"""Zoom lens, 11 elements, 8.8905 to 48.9 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.44  # no value depends on it

POSITIONS = {  # d5, d10, d12, d15, d21, d23
    1: (0.54, 16.0, 5.27, 3.14, 10.43, 0.1569402),
    2: (15.42, 1.86, 4.53, 2.89, 10.68, 0.1662621),
    3: (18.23, 2.58, 1.0, 2.53, 11.04, 0.1782234),
    4: (0.54, 16.0, 5.27, 3.12, 10.45, 0.1589714),
    5: (15.42, 1.86, 4.53, 2.62, 10.95, 0.174127),
    6: (18.23, 2.58, 1.0, 1.92, 11.65, 0.2067986),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.9727, -9.4071e-05, 1.31e-07, 2.417e-09, -3.8505e-11),
    21: (-1.2444, 2.8463e-05, 1.8552e-06, -4.1188e-08, -5.9132e-10),
}  # fmt: skip


def rows(d5, d10, d12, d15, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (56.53, 0.9, 1.8467),  # 1
        (30.55, 5.58, 1.5891),
        (-98.83, 0.2, None),
        (24.64, 3.18, 1.5891),
        (56.13, d5, None),  # 5
        (23.28, 0.85, 1.7432),
        (10.01, 3.37, None),
        (-15.46, 0.85, 1.7432),
        (11.61, 2.57, 1.8467),
        (330.0, d10, None),  # 10
        (-16.65, 0.85, 1.7352),
        (-78.4, d12, None),
        (14.87, 3.8, 1.5891),
        (-31.54, 0.8, None),
        (0.0, d15, None),  # 15
        (14.18, 4.05, 1.713),
        (-112.2, 0.2, None),
        (52.07, 0.85, 1.8052),
        (8.527, 1.08, None),
        (13.85, 2.55, 1.5891),  # 20
        (-44.88, d21, None),
        (0.0, 5.78, 1.5231),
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

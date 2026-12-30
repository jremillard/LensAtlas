"""Zoom lens, 6 elements, 75 to 107 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d6, d10, d12, d14
    1: (3.3346, 12.2233, 0.1, 36.7192, -239.882788),
    2: (10.64884, 13.11322, 3.475127, 26.4693, -239.808949),
    3: (18.5032, 11.6902, 6.46482, 18.6893, -239.742702),
    4: (26.8121, 8.44373, 9.03665, 13.0886, -239.680218),
    5: (36.1109, 3.07643, 10.9228, 10.0, -239.621042),
}

ASPHERES = {  # surface: K, A4
    12: (-3.534751, -3.23263e-07),
}  # fmt: skip


def rows(d4, d6, d10, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (111.5325793, 3.741963833, 1.6297),  # 1
        (-102.6903231, 0.1, None),
        (29.90536906, 8.889701454, 1.587387),
        (25.34858207, d4, None),
        (248.6520381, 3.0, 1.614453),  # 5
        (-126.4800272, d6, None),
        (-24.61105688, 7.570898884, 1.747787),
        (151.2002378, 4.937420668, None),
        (338.0288296, 10.95265452, 1.493233),
        (-29.36925004, d10, None),  # 10
        (350.6016197, 5.460926246, 1.619161),
        (-83.06598823, d12, None),
        (0.0, 240.0, None),
        (-240.0, d14, None),  # 14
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))

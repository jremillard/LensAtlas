"""Zoom lens, 28 elements, 4.65 to 60.45 mm, f/1.9 to 2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 33
EPD = 0.23  # no value depends on it

POSITIONS = {  # d20, d29, d32, d53
    1: (0.96, 38.68, 10.9, 5.005683),
    2: (18.47, 18.6, 13.47, 5.003319),
    3: (43.49, 5.67, 1.38, 4.990697),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    10: (-0.1776, 1.442e-07, 6.807e-08, 1.526e-09, 5.634e-12, 1.692e-12, -1.221e-15, 7.685e-17, -8.064e-18, 6.959e-19, -4.864e-20),
}  # fmt: skip


def rows(d20, d29, d32, d53):
    """Surfaces 1 to 53: radius (0 is flat), thickness, index."""
    return [
        (91.51, 2.5, 1.7725),  # 1
        (33.03, 18.2, None),
        (211.83, 1.8, 1.816),
        (54.2, 13.7, None),
        (-82.25, 1.7, 1.816),  # 5
        (628.49, 0.2, None),
        (110.1, 6.61, 1.80518),
        (-1149.21, 5.2, None),
        (-134.5, 8.2, 1.60311),
        (-52.47, 5.18, None),  # 10
        (-461.39, 9.91, 1.43875),
        (-55.55, 1.65, 1.80518),
        (-85.34, 3.06, None),
        (75.56, 1.65, 1.834),
        (49.42, 18.8, 1.43875),  # 15
        (-80.25, 0.2, None),
        (255.38, 5.83, 1.43387),
        (-182.79, 0.2, None),
        (52.84, 5.34, 1.60311),
        (108.89, d20, None),  # 20
        (20.56, 0.8, 1.883),
        (13.51, 7.04, None),
        (-287.01, 0.8, 1.883),
        (21.79, 4.52, None),
        (-41.24, 4.78, 1.80518),  # 25
        (-12.78, 0.85, 1.883),
        (-91.88, 0.21, None),
        (42.81, 2.55, 1.64769),
        (-174.82, d29, None),
        (-32.71, 0.8, 1.734),  # 30
        (41.75, 2.16, 1.8081),
        (1305.74, d32, None),
        (0.0, 1.46, None),
        (248.93, 3.79, 1.67003),
        (-50.22, 0.16, None),  # 35
        (104.49, 2.54, 1.64),
        (-343.35, 0.16, None),
        (55.38, 6.44, 1.51633),
        (-36.71, 1.0, 1.883),
        (-276.68, 28.0, None),  # 40
        (234.0, 4.02, 1.56732),
        (-37.57, 2.03, None),
        (-62.5, 1.0, 1.883),
        (17.88, 9.22, 1.51633),
        (-39.05, 0.36, None),  # 45
        (75.57, 7.28, 1.48749),
        (-22.0, 1.0, 1.883),
        (-126.97, 0.29, None),
        (71.13, 8.18, 1.48749),
        (-25.4, 4.16, None),  # 50
        (0.0, 33.0, 1.60859),
        (0.0, 13.2, 1.5168),
        (0.0, d53, None),  # 53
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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

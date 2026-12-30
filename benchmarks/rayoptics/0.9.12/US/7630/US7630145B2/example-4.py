"""Zoom lens, 28 elements, 3.85 to 30.8 mm, f/1.9 to 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 33
EPD = 0.19  # no value depends on it

POSITIONS = {  # d20, d29, d32, d53
    1: (0.92, 42.23, 2.0, 4.994112),
    2: (15.77, 25.21, 4.17, 4.999595),
    3: (41.13, 2.9, 1.11, 4.999009),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (5.31, -2.377e-05, 2.505e-06, -2.331e-08, -1.674e-10, 7.043e-12, -1.869e-13, 2.416e-15, -3.805e-18),
    10: (-2.279, -2.829e-06, -1.544e-08, -2.138e-10, 4.243e-10, -1.045e-11, 6.344e-15, 5.283e-15, -9.135e-17),
}  # fmt: skip


def rows(d20, d29, d32, d53):
    """Surfaces 1 to 53: radius (0 is flat), thickness, index."""
    return [
        (165.46, 2.5, 1.883),  # 1
        (34.85, 18.29, None),
        (529.68, 1.85, 1.755),
        (48.3, 14.09, None),
        (-103.4, 1.75, 1.755),  # 5
        (169.59, 3.33, None),
        (108.78, 8.5, 1.80518),
        (-154.1, 0.66, None),
        (279.43, 9.89, 1.51633),
        (-57.22, 9.14, None),  # 10
        (1124.15, 7.15, 1.48749),
        (-70.62, 1.65, 2.0033),
        (-282.24, 0.2, None),
        (162.11, 1.65, 2.0033),
        (48.08, 10.17, 1.497),  # 15
        (-370.64, 0.2, None),
        (99.92, 8.82, 1.72916),
        (-78.32, 0.2, None),
        (111.95, 3.93, 1.72916),
        (1145.23, d20, None),  # 20
        (34.31, 0.75, 1.883),
        (12.66, 3.86, None),
        (199.89, 0.75, 1.883),
        (95.18, 2.08, None),
        (-49.87, 4.94, 1.8081),  # 25
        (-12.03, 0.8, 1.883),
        (262.19, 0.2, None),
        (26.38, 2.4, 1.53172),
        (137.75, d29, None),
        (-25.64, 0.75, 1.7725),  # 30
        (63.84, 2.45, 1.80518),
        (-124.67, d32, None),
        (0.0, 1.4, None),
        (1405.06, 2.65, 1.7495),
        (-55.05, 0.2, None),  # 35
        (217.12, 2.82, 1.51742),
        (-63.46, 0.2, None),
        (57.95, 5.16, 1.53172),
        (-32.0, 1.2, 1.883),
        (-173.83, 30.0, None),  # 40
        (1388.98, 3.31, 1.48749),
        (-42.98, 0.15, None),
        (86.36, 1.2, 1.883),
        (18.24, 6.6, 1.48749),
        (-73.04, 0.16, None),  # 45
        (26.38, 6.71, 1.48749),
        (-27.04, 1.2, 1.883),
        (41.53, 5.7, None),
        (57.27, 5.53, 1.62041),
        (-28.09, 4.0, None),  # 50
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

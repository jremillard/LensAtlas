"""Zoom lens, 28 elements, 4.5 to 58.5 mm, f/1.9 to 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 33
EPD = 0.23  # no value depends on it

POSITIONS = {  # d20, d29, d32, d53
    1: (0.87, 41.26, 10.97, 7.891289),
    2: (18.8, 20.84, 13.45, 7.896477),
    3: (44.54, 6.81, 1.73, 7.927502),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (119.0, -1.55e-06, 2.3e-06, -2.45e-08, -2.93e-10, 1.01e-11, -2.84e-13, 9.364e-15, -1.097e-16, -1.513e-18, 2.268e-20),
    10: (2.11, 1.146e-07, 6.414e-07, 1.902e-08, -5.035e-10, -1.004e-11, 1.602e-14, -4.975e-15, 5.781e-16, 7.233e-18, -4.668e-19),
    13: (-6.382, -2.48e-07, 6.17e-07, -1.124e-08, 3.285e-10, 1.035e-12, 3.831e-13, -6.945e-15, -3.157e-16, -6.892e-18, 4.069e-19),
}  # fmt: skip


def rows(d20, d29, d32, d53):
    """Surfaces 1 to 53: radius (0 is flat), thickness, index."""
    return [
        (497.52, 2.5, 1.7725),  # 1
        (32.17, 15.86, None),
        (135.37, 1.85, 1.7725),
        (57.5, 12.06, None),
        (-120.19, 1.75, 1.7725),  # 5
        (318.88, 0.15, None),
        (87.28, 6.75, 1.80515),
        (-2477.5, 1.5, None),
        (1284.95, 7.05, 1.60311),
        (-87.47, 5.37, None),  # 10
        (242.24, 10.44, 1.43875),
        (-54.35, 1.65, 1.64769),
        (-208.11, 0.15, None),
        (235.97, 1.65, 1.72047),
        (52.82, 12.11, 1.43875),  # 15
        (-174.62, 0.18, None),
        (212.48, 9.56, 1.497),
        (-74.43, 0.18, None),
        (76.17, 8.76, 1.618),
        (-233.56, d20, None),  # 20
        (35.96, 0.75, 1.883),
        (13.77, 3.91, None),
        (-5552.73, 0.75, 1.834),
        (43.19, 3.12, None),
        (-34.98, 5.48, 1.78472),  # 25
        (-10.96, 0.8, 1.883),
        (-96.35, 0.14, None),
        (46.68, 2.6, 1.5927),
        (-88.17, d29, None),
        (-28.22, 0.75, 1.741),  # 30
        (47.25, 2.3, 1.8081),
        (-274.87, d32, None),
        (0.0, 1.4, None),
        (464.16, 2.72, 1.72),
        (-73.84, 0.15, None),  # 35
        (234.26, 3.21, 1.64),
        (-72.79, 0.22, None),
        (52.81, 6.61, 1.51633),
        (-39.65, 1.0, 1.883),
        (-562.71, 34.0, None),  # 40
        (167.08, 4.14, 1.56732),
        (-43.83, 0.3, None),
        (-158.58, 1.0, 1.883),
        (18.05, 7.79, 1.51633),
        (-71.92, 0.2, None),  # 45
        (41.32, 6.9, 1.51633),
        (-25.55, 1.0, 1.883),
        (151.29, 0.88, None),
        (46.0, 7.16, 1.51633),
        (-29.05, 4.0, None),  # 50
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

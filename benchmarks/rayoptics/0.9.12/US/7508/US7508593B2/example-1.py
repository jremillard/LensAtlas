"""Zoom lens, 9 elements, 6.41 to 38 mm, f/3.51 to 5.02. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.32  # no value depends on it

POSITIONS = {  # d6, d10, d13, d18, d20
    1: (0.7, 9.45, 15.13, 3.92, 6.89),
    2: (6.33, 3.81, 8.34, 10.84, 6.69),
    3: (9.65, 0.5, 0.5, 22.41, 3.02),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 5.53951e-05, 7.45682e-08, -9.62928e-09, 1.38032e-10),
    8: (0.0, -0.000842944, -9.21809e-06, -5.4573e-08, -2.27292e-08),
    14: (0.0, -0.000270333, -3.78969e-07, -5.13874e-08, -1.72465e-09),
    15: (0.0, 0.000157395, 3.03758e-07, -1.03104e-07, 0.0),
    20: (0.0, 0.000154489, -3.15169e-06, 1.49728e-07, -4.48517e-09),
}  # fmt: skip


def rows(d6, d10, d13, d18, d20):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (-130.174, 1.2, 1.92286),  # 1
        (43.086, 0.94, None),
        (0.0, 13.8, 1.801),
        (0.0, 0.2, None),
        (16.322, 2.56, 1.76802),  # 5
        (-47.877, d6, None),
        (-35.713, 1.0, 1.8061),
        (5.604, 2.17, None),
        (14.804, 1.56, 1.92286),
        (41.407, d10, None),  # 10
        (18.499, 1.39, 1.92286),
        (29.001, 0.8, None),
        (0.0, d13, None),
        (8.547, 4.15, 1.497),
        (-13.837, 0.2, None),  # 15
        (48.789, 3.81, 1.618),
        (-7.488, 0.65, 1.64769),
        (7.488, d18, None),
        (19.943, 2.32, 1.52542),
        (-25.502, d20, None),  # 20
        (0.0, 0.75, 1.51633),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.37, None),  # 24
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

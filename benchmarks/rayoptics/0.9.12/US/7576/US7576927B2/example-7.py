"""Zoom lens, 8 elements, 6.62 to 32.03 mm, f/3.92 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.33  # no value depends on it

POSITIONS = {  # d2, d6, d13, d15
    1: (0.71, 15.87, 3.88, 4.09),
    2: (5.73, 8.1, 8.34, 5.74),
    3: (11.73, 1.77, 13.07, 8.38),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.694, 6.14212e-06, 2.651e-07, 9.42196e-09, -3.84274e-12),
    2: (-24.719, -3.26002e-05, 1.23035e-06, -1.54692e-09, 1.34047e-11),
    3: (-24.002, 0.000228397, -4.71199e-06, 1.06101e-08, 4.53768e-10),
    4: (-0.448, 0.000698069, 2.90492e-06, -2.7084e-08, -7.27663e-09),
    8: (-0.263, -0.000168267, 4.60773e-05, -1.56338e-06, 4.67614e-07),
    9: (29.398, 0.000545975, 3.91554e-05, 5.61313e-07, 3.74597e-07),
}  # fmt: skip


def rows(d2, d6, d13, d15):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (25.228, 3.13, 1.497),  # 1
        (-39.416, d2, None),
        (-17.053, 0.79, 1.8061),
        (6.915, 1.62, None),
        (8.938, 1.62, 1.92286),  # 5
        (14.637, d6, None),
        (0.0, -0.2, None),
        (5.928, 1.42, 1.7432),
        (-32.457, 0.46, None),
        (8.74, 1.89, 1.56883),  # 10
        (-26.44, 0.01, 1.56384),
        (-26.44, 0.56, 1.80518),
        (3.865, d13, None),
        (14.479, 2.31, 1.65412),
        (-39.388, d15, None),  # 15
        (0.0, 0.81, 1.54771),
        (0.0, 0.57, None),
        (0.0, 0.47, 1.51633),
        (0.0, 0.6, None),  # 19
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

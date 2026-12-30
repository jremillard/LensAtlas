"""Zoom lens, 14 elements, 12.4681 to 57.7798 mm, f/2.92793 to 4.14126. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.62  # no value depends on it

POSITIONS = {  # d5, d13, d23, d25, d27, d29
    1: (0.5, 24.5675, 3.0816, 8.1182, 11.7559, 1.02802),
    2: (12.8474, 7.0402, 4.1, 7.8779, 23.0472, 1.03775),
    3: (33.0442, 0.2, 3.0816, 13.3915, 34.0692, 0.9535),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    8: (0.0, 8.41481e-05, 4.06802e-07, -1.48458e-08, 3.4851e-10, -3.58432e-12, 1.73908e-14),
    9: (0.0, 1.95072e-05, -1.21165e-07, -3.89838e-09, 3.97125e-11, 0.0, 0.0),
    15: (0.0, -1.26441e-06, -2.18351e-07, 2.23556e-09, -1.25056e-10, 1.29159e-12, -6.59727e-15),
    16: (0.0, 2.75736e-05, -1.69569e-07, -8.34041e-10, -3.86512e-11, 9.87915e-14, 5.15723e-17),
    22: (4.53865, -4.14226e-05, -8.91467e-07, 7.58704e-09, -2.2232e-10, 6.82602e-13, 0.0),
    23: (0.0, -7.9501e-06, -9.49523e-07, 1.05037e-08, -2.3119e-10, 8.31223e-13, 0.0),
    24: (0.0, 0.00010817, -2.5361e-06, 3.93661e-08, -2.89378e-10, 0.0, 0.0),
    25: (0.0, 0.000113589, -2.5477e-06, 3.92112e-08, -3.05452e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d23, d25, d27, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (115.9383, 1.5, 1.71736),  # 1
        (67.8652, 4.1348, 1.59349),
        (449.5582, 0.2, None),
        (51.9054, 4.0971, 1.618),
        (166.745, d5, None),  # 5
        (100.5557, 0.9, 1.85011),
        (11.1792, 4.6193, None),
        (303.6495, 2.0, 1.5176),
        (79.1358, 5.099, None),
        (-12.3156, 0.75, 1.59282),  # 10
        (-23.3621, 0.2, None),
        (-219.8079, 1.9604, 1.92286),
        (-36.3404, d13, None),
        (0.0, 2.3, None),
        (20.8789, 2.4569, 1.68893),  # 15
        (107.8523, 5.0417, None),
        (26.6558, 4.2, 1.62691),
        (-32.3108, 0.5, None),
        (-109.197, 0.7, 1.99522),
        (12.3946, 4.8797, 1.497),  # 20
        (-64.3483, 0.4, None),
        (29.0859, 3.1, 1.58699),
        (-55.7713, d23, None),
        (150.0469, 1.0, 1.80569),
        (22.533, d25, None),  # 25
        (29.9038, 1.7394, 1.92286),
        (49.6934, d27, None),
        (0.0, 4.2, 1.5168),
        (0.0, d29, None),  # 29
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

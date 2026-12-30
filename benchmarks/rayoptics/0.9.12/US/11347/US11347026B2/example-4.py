"""Projection zoom lens with an image inside, 19 elements, 8.79 to 8.66 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 24
EPD = 0.43  # no value depends on it

POSITIONS = {  # d13, d21, d23, d33
    1: (2.725, 7.267, 23.895, 4.517),
    2: (3.597, 5.562, 24.182, 5.062),
    3: (2.0, 8.673, 23.731, 4.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 5.14563e-06, -4.31485e-10, 3.21002e-12, -4.1879e-15, 8.09777e-19, 0.0),
    4: (-0.628478, -1.70995e-05, 2.11187e-08, 1.82247e-11, -1.86998e-13, 1.53461e-16, 0.0),
    14: (0.0, -3.26127e-06, -1.22846e-09, 1.99537e-12, -7.84711e-15, 9.12634e-18, -4.61432e-21),
    16: (0.0, -2.15738e-05, 5.35155e-08, -5.60339e-11, 4.62602e-14, 0.0, 0.0),
    17: (0.0, -7.74211e-05, 1.59385e-07, -4.18206e-10, 4.41204e-13, -9.52763e-28, -1.65042e-18),
    34: (0.0, -6.87581e-07, -6.99828e-10, 1.95465e-12, -9.53152e-15, 1.6215e-17, -1.24616e-20),
}  # fmt: skip


def rows(d13, d21, d23, d33):
    """Surfaces 1 to 38: radius (0 is flat), thickness, index."""
    return [
        (65.7675, 4.0, 1.6968),  # 1
        (35.4636, 6.0, None),
        (49.7112, 3.5, 1.80625),
        (18.0, 27.9319, None),
        (-25.0, 2.0, 1.84666),  # 5
        (42.8178, 8.8278, 1.618),
        (-21.015, 2.0, None),
        (79.4301, 4.7766, 1.618),
        (-23.0, 1.8, 1.84666),
        (58.6068, 5.5148, 1.618),  # 10
        (-30.297, 27.3884, None),
        (84.7195, 5.8394, 1.80809),
        (0.0, d13, None),
        (35.0182, 10.6265, 1.84666),
        (240.873, 40.0648, None),  # 15
        (-50.0, 2.5, 1.58313),
        (19.7594, 16.3862, None),
        (-43.0184, 5.4123, 1.8061),
        (-31.4626, 4.7117, None),
        (0.0, 5.1806, 1.8061),  # 20
        (-67.543, d21, None),
        (42.6261, 6.1597, 1.85478),
        (188.7726, d23, None),
        (0.0, 10.0979, None),
        (-42.1638, 1.5, 1.80518),  # 25
        (23.5173, 8.3979, 1.48749),
        (-24.264, 3.5477, None),
        (-18.3332, 2.0, 1.68893),
        (0.0, 1.0, None),
        (344.1939, 9.9962, 1.43875),  # 30
        (-25.7273, 1.0429, None),
        (144.7302, 8.0975, 1.53775),
        (-40.3564, d33, None),
        (65.9354, 5.2961, 1.61881),
        (-6705.4987, 4.0, None),  # 35
        (0.0, 38.5, 1.51633),
        (0.0, 19.5, 1.80518),
        (0.0, 8.5065, None),  # 38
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
# The patent leaves out the minus sign.
out["f_1"] = abs(focal_length(lens))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = abs(focal_length(lens))
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = abs(focal_length(lens))
print(json.dumps(out))

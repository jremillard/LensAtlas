"""Zoom projection lens, 22.0 to 36.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d10, d12, d15, d22
    1: (14.069, 33.9164, 25.7779, 7.2136, 0.9),
    2: (2.4, 2.0357, 37.9623, 2.6045, 36.8743),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.86529, -2.10552e-05, 1.11564e-07, -4.35408e-10, 1.14943e-12, -1.36179e-15),
    4: (-4.3291, -3.04578e-06, 4.22209e-08, -3.68497e-10, 1.21913e-12, -1.83226e-15),
    21: (-65.86607, -1.24675e-05, 2.94309e-08, -1.16213e-10, 3.39774e-13, -3.00719e-16),
    22: (-7.91329, -1.00648e-05, 1.52133e-08, -6.09115e-11, 1.87901e-13, -1.40099e-16),
}  # fmt: skip


def rows(d8, d10, d12, d15, d22):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (48.17797, 2.1, 1.80518),  # 1
        (21.02255, 6.8699, None),
        (39.48183, 3.1, 1.52996),
        (24.03284, 11.1736, None),
        (-27.29939, 1.75, 1.48749),  # 5
        (-1618.318, 1.5, None),
        (-265.48769, 4.3994, 1.834),
        (-56.18928, d8, None),
        (139.879, 4.7985, 1.834),
        (-107.50029, d10, None),  # 10
        (51.95061, 4.576, 1.60342),
        (321.40468, d12, None),
        (0.0, 1.6086, None),
        (-39.83686, 1.5, 1.7552),
        (-310.77422, d15, None),  # 15
        (-372.48925, 1.5, 1.834),
        (34.47372, 5.743, 1.48749),
        (-101.37253, 0.15, None),
        (63.73334, 7.8842, 1.48749),
        (-43.26493, 0.15, None),  # 20
        (-106.36784, 4.15, 1.52996),
        (-53.96491, d22, None),
        (57.67619, 5.1699, 1.48749),
        (-452.65497, 1.45, None),
        (0.0, 55.0, 1.84666),  # 25
        (0.0, 3.8, 1.51633),
        (0.0, 8.6222, None),  # 27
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
print(json.dumps(out))

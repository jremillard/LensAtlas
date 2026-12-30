"""Projection system with an image inside, 19 lenses, f/1.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.2  # no value depends on it

POSITIONS = {  # d23, d31, d37, d39
    1: (13.249, 2.876, 9.827, 500.0),
    2: (13.501, 2.828, 9.623, 411.8),
    3: (13.033, 2.894, 10.025, 662.0),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    22: (-0.83056, 0.0, -6.0885e-05, 0.0, 2.2021e-08, 0.0, 3.3464e-10, 0.0, -1.1791e-12, 0.0, 1.1035e-15),
    23: (0.0, 0.0, -2.096e-05, 0.0, 7.9356e-08, 0.0, -1.2616e-10, 0.0, -8.8856e-14, 0.0, 2.3897e-16),
    34: (3.61782, 0.0, -5.6942e-05, 0.0, -1.4915e-06, 0.0, 2.4781e-09, 0.0, -9.9726e-11, 0.0, 0.0),
    35: (2.29596, 0.0, 2.7361e-05, 0.0, -8.3729e-07, 0.0, -1.4105e-09, 0.0, 2.7887e-11, 0.0, 0.0),
    38: (-10.43805, -0.00089438, 1.5704e-05, 5.9605e-08, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    39: (-18.28587, -0.00047878, 4.8796e-06, 1.6251e-07, -4.5075e-09, -6.0249e-11, 1.6968e-12, 3.0882e-14, -8.4813e-16, 0.0, 0.0),
}  # fmt: skip


def rows(d23, d31, d37, d39):
    """Surfaces 1 to 39: radius (0 is flat), thickness, index."""
    return [
        (0.0, 25.91, 1.5168),  # 1
        (0.0, 1.0, None),
        (46.242, 6.5, 1.84666),
        (-88.6, 6.1, None),
        (61.723, 4.004, 1.6779),  # 5
        (-84.388, 0.1, None),
        (26.936, 5.423, 1.497),
        (-33.25, 1.2, 1.84666),
        (22.17, 5.4, None),
        (-15.388, 1.2, 1.84666),  # 10
        (35.744, 5.743, 1.757),
        (-20.876, 6.0, None),
        (0.0, 37.22, None),
        (-137.711, 5.5, 1.51633),
        (-46.489, 19.4, None),  # 15
        (-723.365, 3.5, 1.85026),
        (-192.502, 0.1, None),
        (111.913, 6.0, 1.834),
        (11449.858, 35.0, None),
        (0.0, 80.0, None),  # 20
        (0.0, 20.0, None),
        (14.606, 13.098, 1.51633),
        (-3444.687, d23, None),
        (479.065, 2.0, 1.85896),
        (29.727, 11.0, 1.59522),  # 25
        (-51.015, 0.1, None),
        (20.308, 6.906, 1.497),
        (50.51, 0.2, None),
        (15.716, 8.0, 1.497),
        (-72.826, 1.2, 1.8),  # 30
        (34.078, d31, None),
        (58.134, 10.466, 1.801),
        (2732.624, 5.407, None),
        (-18.75, 2.0, 1.8322),
        (-20.94, 2.671, None),  # 35
        (-11.097, 2.0, 1.92286),
        (-27.52, d37, None),
        (-32.603, 5.0, 1.53116),
        (26.0, d39, None),  # 39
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
out["f"] = abs(focal_length(lens))
print(json.dumps(out))

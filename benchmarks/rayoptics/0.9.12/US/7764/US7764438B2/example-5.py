"""Zoom lens, 7 elements, 6.8 to 32.47 mm, f/3.29 to 5.16. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.34  # no value depends on it

POSITIONS = {  # d3, d7, d11, d13
    1: (1.1, 6.883, 3.107, 5.769),
    2: (3.458, 4.857, 3.981, 6.902),
    3: (5.878, 3.232, 4.857, 7.98),
    4: (7.996, 2.045, 8.23, 7.637),
    5: (9.456, 1.0, 13.689, 6.106),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-6.549, 3.54953e-05, 9.31006e-08, -8.16434e-09, 1.01788e-10, 0.0),
    4: (-16.672, -0.00193339, 6.97597e-05, 4.85947e-06, -4.15553e-07, 7.98697e-09),
    5: (-0.229, 0.000124912, -0.00038668, 4.82554e-05, -1.99103e-06, 0.0),
    11: (-10.633, 0.00328941, 5.5432e-05, 4.25192e-05, -3.07332e-06, 0.0),
    12: (1.413, -0.000330498, 1.09389e-05, -4.33644e-06, 1.24136e-07, 0.0),
    13: (-469.916, -0.000941535, 4.48707e-05, -4.94893e-06, 1.21165e-07, 0.0),
}  # fmt: skip


def rows(d3, d7, d11, d13):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (15.042, 0.9, 1.92286),  # 1
        (12.868, 3.469, 1.497),
        (-29.2, d3, None),
        (-8.161, 0.9, 1.883),
        (4.702, 0.946, None),  # 5
        (8.967, 1.7, 1.92286),
        (48.545, d7, None),
        (0.0, 0.1, None),
        (4.77, 3.834, 1.72916),
        (-14.556, 0.9, 1.84666),  # 10
        (16.141, d11, None),
        (27.554, 1.9, 1.7432),
        (-41.037, d13, None),
        (0.0, 0.5, 1.54771),
        (0.0, 0.5, None),  # 15
        (0.0, 0.5, 1.51633),
        (0.0, 0.6, None),  # 17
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

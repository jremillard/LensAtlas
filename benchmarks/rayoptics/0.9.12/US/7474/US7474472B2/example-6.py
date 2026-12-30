"""Zoom lens, 7 elements, 8.06 to 22.88 mm, f/1.86 to 2.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.4  # no value depends on it

POSITIONS = {  # d3, d8, d10, d12
    1: (16.66, 7.78, 1.87, 2.27),
    2: (7.71, 7.73, 4.02, 3.11),
    3: (1.1, 15.29, 9.1, 1.55),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.56906e-05, -1.29413e-06, 8.45917e-08, -2.6646e-09, 3.93437e-11, -2.22233e-13),
    4: (1.054, -0.000158746, -3.45221e-06, 8.56173e-08, -1.87648e-09, 0.0, 0.0),
    9: (-1.904, -0.000466723, -1.21485e-05, -5.97308e-07, 0.0, 0.0, 0.0),
    10: (0.0, -0.000704701, -2.17479e-05, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, 0.000963721, -3.46884e-06, 2.58483e-08, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d8, d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-78.142, 0.9, 1.7432),  # 1
        (8.767, 2.0, 2.0017),
        (12.214, d3, None),
        (11.533, 2.27, 1.7432),
        (40.855, 0.55, 1.84666),  # 5
        (7.068, 3.3, 1.883),
        (-115.072, 0.0, None),
        (0.0, d8, None),
        (12.459, 2.0, 1.6935),
        (30.922, d10, None),  # 10
        (-14.299, 1.0, 1.68893),
        (-18.793, d12, None),
        (0.0, 0.74, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),  # 15
        (0.0, 0.5, None),  # 16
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

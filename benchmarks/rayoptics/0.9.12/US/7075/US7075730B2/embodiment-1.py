"""Zoom lens, 13 elements, 10.3 to 20.1 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.52  # no value depends on it

POSITIONS = {  # d7, d12, d18, d23
    1: (25.35, 0.56, 9.33, 36.545978),
    2: (14.63, 5.83, 4.05, 43.5089),
    3: (9.97, 8.96, 0.93, 50.479197),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 2.02239e-05, -4.37934e-08, 6.66016e-11, -4.35169e-14, 9.13878e-18),
    5: (0.0, -9.41879e-06, -2.53762e-07, 6.33799e-10, 1.28832e-12, -5.07824e-15),
    23: (0.0, 5.81996e-05, 2.75462e-07, 1.13007e-09, 3.0435e-11, -2.12316e-13),
}  # fmt: skip


def rows(d7, d12, d18, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (146.274, 2.2, 1.6779),  # 1
        (17.828, 14.01, None),
        (1661.193, 1.2, 1.834807),
        (17.632, 0.15, 1.49171),
        (15.816, 1.3, None),  # 5
        (17.928, 4.0, 1.84666),
        (36.306, d7, None),
        (61.096, 1.1, 1.834),
        (12.118, 5.0, 1.526366),
        (-338.384, 0.09, None),  # 10
        (21.035, 2.8, 1.624799),
        (-46.951, d12, None),
        (0.0, 1.5, None),
        (-31.514, 1.2, 1.795274),
        (65.002, 0.32, None),  # 15
        (94.188, 1.0, 1.594947),
        (17.52, 3.0, 1.764821),
        (-1129.575, d18, None),
        (16.616, 4.4, 1.43875),
        (-25.027, 0.09, None),  # 20
        (-90.406, 0.75, 1.834),
        (13.774, 5.0, 1.48749),
        (-25.212, d23, None),  # 23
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

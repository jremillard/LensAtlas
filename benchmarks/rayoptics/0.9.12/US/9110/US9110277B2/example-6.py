"""Projection zoom lens, 8 elements, 13.83 to 22.19 mm, f/1.49 to 2.01. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.68  # no value depends on it

POSITIONS = {  # d2, d4, d6, d8, d14
    1: (7.79, 38.65, 15.77, 11.86, 1.1),
    2: (7.35, 32.11, 8.3, 13.9, 13.12),
    3: (4.28, 30.53, 1.0, 15.42, 23.34),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 2.0258e-05, -6.0588e-08, 9.3752e-11, 0.0, 0.0),
    4: (0.0, -2.179e-06, -8.6276e-08, -2.3525e-10, 1.3339e-12, -3.334e-15),
    5: (0.0, -1.8678e-06, -7.7625e-10, 0.0, 0.0, 0.0),
    12: (7.3638, 1.8664e-05, 1.1791e-08, -5.7228e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d4, d6, d8, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (1000.0, 2.0, 1.51633),  # 1
        (26.388, d2, None),
        (38.298, 3.0, 1.53116),
        (18.037, d4, None),
        (46.694, 3.5, 1.60737),  # 5
        (107.516, d6, None),
        (36.813, 4.92, 1.7432),
        (-340.218, d8, None),
        (0.0, 5.57, None),
        (-31.971, 1.9, 1.84666),  # 10
        (37.694, 6.22, 1.58913),
        (-107.95, 3.46, None),
        (-74.233, 4.28, 1.58913),
        (-22.807, d14, None),
        (33.873, 5.2, 1.58913),  # 15
        (-181.255, 5.75, None),
        (0.0, 25.75, 1.51633),
        (0.0, 3.0, None),  # 18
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

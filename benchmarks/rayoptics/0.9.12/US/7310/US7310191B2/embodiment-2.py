"""Zoom lens, 7 elements, 4.83 to 16.5 mm, f/2.99 to 5.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.24  # no value depends on it

POSITIONS = {  # d4, d12, d14
    1: (16.24, 2.7, 4.39),
    2: (6.86, 7.9, 3.93),
    3: (1.68, 17.3, 2.6),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.7285, 0.0001632, -1.177e-05, 3.548e-07, -1.538e-09, 0.0),
    4: (0.0, -0.0001619, 7.984e-06, -2.917e-07, 2.109e-09, 0.0),
    6: (-0.1425, -0.0004078, 1.138e-05, -7.29e-06, 7.546e-07, 0.0),
    14: (0.0, 0.0002119, -1.102e-05, 1.904e-07, 1.254e-08, -4.126e-10),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (97.238, 1.3, 1.878),  # 1
        (6.116, 2.181, None),
        (15.696, 1.778, 1.996),
        (62.842, d4, None),
        (0.0, 0.3, None),  # 5
        (4.711, 1.5, 1.804),
        (20.93, 0.3, None),
        (8.092, 0.8, 1.697),
        (52.433, 0.4, 1.805),
        (3.521, 0.419, None),  # 10
        (24.775, 0.993, 1.697),
        (-24.775, d12, None),
        (33.551, 1.438, 1.518),
        (-15.27, d14, None),
        (0.0, 0.9, 1.517),  # 15
        (0.0, 0.87, None),  # 16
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

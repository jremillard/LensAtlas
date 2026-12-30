"""Zoom lens for video cameras, 12 elements, 1 to 22.55 mm, f/1.85 to 3.98. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d21, d26
    1: (0.18, 6.25, 2.79, 0.4829678),
    2: (4.78, 1.65, 1.17, 2.092356),
    3: (6.08, 0.35, 3.07, 0.1420049),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (2.64239, 0.00673912, 0.000262124, 0.00371477, 0.0),
    15: (-3.31127, 0.0218668, -0.00138403, -0.00175691, 0.00128774),
    16: (40.0, 0.00594845, -0.000105613, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d21, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (12.297, 0.38, 1.84666),  # 1
        (6.682, 1.52, 1.603112),
        (-120.232, 0.05, None),
        (6.114, 0.88, 1.696797),
        (16.311, d5, None),  # 5
        (12.864, 0.2, 1.834),
        (1.344, 0.74, None),
        (-3.873, 0.2, 1.81474),
        (-75.0, 0.07, None),
        (2.319, 0.7, 1.84666),  # 10
        (-3.711, 0.04, None),
        (-3.139, 0.17, 1.806098),
        (3.131, d13, None),
        (0.0, 0.38, None),
        (2.489, 0.85, 1.583126),  # 15
        (25.305, 0.1, None),
        (5.216, 0.2, 1.84666),
        (2.738, 0.33, None),
        (12.789, 0.55, 1.51633),
        (-4.292, 0.5, None),  # 20
        (0.0, d21, None),
        (3.06, 0.7, 1.51633),
        (-2.829, 0.17, 1.84666),
        (-5.411, 0.75, None),
        (0.0, 0.82, 1.51633),  # 25
        (0.0, d26, None),  # 26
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

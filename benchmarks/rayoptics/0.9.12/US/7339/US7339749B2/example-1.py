"""Zoom lens, 6 elements, 6.45 to 18.59 mm, f/2.82 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.32  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (14.87, 5.32, 1.89),
    2: (6.71, 9.39, 2.36),
    3: (2.07, 16.87, 3.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0917, -0.000342, 4.94e-06, -1.26e-06, 4.54e-08, -1.07e-09),
    6: (-1.35, -8.81e-05, 1.5e-05, -5.43e-07, 0.0, 0.0),
    7: (0.359, 8.86e-05, 1.94e-05, -6.38e-07, 0.0, 0.0),
    12: (-0.911, 0.000321, -9.52e-06, 3.83e-07, -8.41e-09, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (82.28, 1.5, 1.80495),  # 1
        (5.964, 1.98, None),
        (9.004, 2.3, 1.84666),
        (17.26, d4, None),
        (0.0, 0.15, None),  # 5
        (9.068, 2.0, 1.58223),
        (-20.88, 0.15, None),
        (7.721, 2.68, 1.72916),
        (-7.721, 0.7, 1.64769),
        (3.968, d10, None),  # 10
        (-200.0, 2.2, 1.52542),
        (-9.233, d12, None),
        (0.0, 0.77, 1.54771),
        (0.0, 0.8, None),
        (0.0, 0.5, 1.51633),  # 15
        (0.0, 0.8, None),  # 16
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

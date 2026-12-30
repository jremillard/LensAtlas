"""Zoom lens, 6 elements, 6.46 to 18.59 mm, f/3 to 5.33. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.32  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (14.25, 5.76, 1.18),
    2: (6.4, 10.11, 1.0),
    3: (1.4, 16.81, 1.56),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.838, -6.54143e-05, -3.82957e-05, 2.14452e-06, -4.23358e-08),
    4: (0.0, -0.000373404, -4.02332e-05, 2.38711e-06, -5.3481e-08),
    6: (-4.773, -0.0016335, -6.65602e-05, -2.50994e-06, 0.0),
    7: (2.932, -5.94103e-05, -2.65976e-05, 2.3354e-06, 0.0),
    12: (-0.704, 0.000173265, 1.85462e-06, -1.45809e-07, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (40.804, 0.9, 1.804),  # 1
        (6.218, 1.95, None),
        (15.243, 2.0, 1.84666),
        (43.725, d4, None),
        (0.0, 0.1, None),  # 5
        (45.0, 2.0, 1.58313),
        (-7.732, 0.2, None),
        (4.026, 1.8, 1.60311),
        (6.815, 0.8, 1.84666),
        (3.066, d10, None),  # 10
        (60.253, 2.51, 1.52542),
        (-10.285, d12, None),
        (0.0, 0.96, 1.54771),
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

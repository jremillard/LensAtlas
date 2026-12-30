"""Zoom lens, 10 elements, 6.45 to 18.62 mm, f/3.5 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.32  # no value depends on it

POSITIONS = {  # d6, d11, d14, d17, d19
    1: (0.6, 7.7, 4.28, 3.97, 2.98),
    2: (4.11, 4.15, 2.54, 3.93, 4.75),
    3: (7.41, 0.9, 0.9, 3.09, 7.23),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -0.000142787, 5.20969e-06, -2.70467e-07, 7.69228e-09),
    6: (0.0, 4.6621e-05, 5.40371e-06, -2.77354e-07, 7.90983e-09),
    13: (0.0, 8.06284e-05, -0.0001545, 2.72105e-05, -1.72771e-06),
    14: (0.0, 0.000167854, -0.000165114, 2.81941e-05, -1.73858e-06),
    15: (0.0, -0.000143067, -2.86767e-05, 4.50634e-06, -2.10252e-07),
}  # fmt: skip


def rows(d6, d11, d14, d17, d19):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (-64.65, 0.8, 1.80518),  # 1
        (10.22, 1.2, None),
        (0.0, 7.0, 1.84666),
        (0.0, 0.15, None),
        (12.96, 2.5, 1.7432),  # 5
        (-13.9, d6, None),
        (21.63, 0.8, 1.79952),
        (8.619, 1.2, None),
        (-9.218, 0.8, 1.8061),
        (6.493, 1.8, 1.84666),  # 10
        (-169.6, d11, None),
        (0.0, 0.4, None),
        (16.83, 1.5, 1.76802),
        (-189.4, d14, None),
        (13.76, 2.5, 1.7432),  # 15
        (-5.453, 0.8, 1.84666),
        (-13.5, d17, None),
        (40.32, 0.7, 1.801),
        (5.7, d19, None),
        (7.537, 2.3, 1.497),  # 20
        (-24967.7, 1.2, None),
        (0.0, 0.88, 1.54771),
        (0.0, 0.89, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.6, None),  # 25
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

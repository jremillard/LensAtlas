"""Zoom lens, 6 elements, 8 to 22.2 mm, f/2.7 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.4  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (17.38, 4.59, 4.17, -0.010094),
    2: (7.92, 10.83, 3.69, -0.010635),
    3: (2.5, 19.96, 2.99, -0.026428),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, -0.00015872, 4.4437e-07, -4.6622e-08),
    6: (0.0, -0.00018809, 0.0, 0.0),
    7: (0.0, 0.0001299, 0.0, 0.0),
    11: (0.0, -0.000154, 2.005e-06, -3.4241e-08),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (323.245, 0.9, 1.804),  # 1
        (7.947, 2.75, None),
        (31.421, 2.3, 1.80518),
        (-75.831, d4, None),
        (0.0, 1.0, None),  # 5
        (9.59, 3.2, 1.5924),
        (-19.086, 0.17, None),
        (17.125, 2.25, 1.804),
        (-45.862, 3.02, 1.72825),
        (5.699, d10, None),  # 10
        (41.711, 2.8, 1.58913),
        (-18.4, d12, None),
        (0.0, 2.7, 1.51633),
        (0.0, d14, None),  # 14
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

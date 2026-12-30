"""Zoom lens, 7 elements, 6.6 to 31 mm, f/3.3 to 5.98. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.33  # no value depends on it

POSITIONS = {  # d2, d6, d12, d14
    1: (1.0, 13.6, 2.09, 4.91),
    2: (7.15, 6.16, 5.52, 6.14),
    3: (13.26, 1.17, 12.48, 5.31),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -7.88447e-05, 1.59276e-06, -3.3003e-08, 1.70193e-10),
    2: (0.0, -8.23664e-05, 3.02336e-06, -7.05046e-08, 5.38822e-10),
    3: (0.0, 0.000205452, 8.05408e-06, -3.65123e-07, 3.68265e-09),
    4: (0.0, -0.000319761, 1.71624e-05, -3.30855e-07, -3.11653e-08),
    8: (0.519, -0.00042379, -1.2085e-05, -2.19592e-06, 1.45923e-07),
    9: (0.0, 0.00017451, -2.6792e-05, 6.90209e-07, 8.25924e-08),
}  # fmt: skip


def rows(d2, d6, d12, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (23.873, 2.99, 1.497),  # 1
        (-44.414, d2, None),
        (-20.859, 0.96, 1.8061),
        (5.834, 1.4, None),
        (9.671, 1.89, 1.92286),  # 5
        (23.735, d6, None),
        (0.0, 1.15, None),
        (6.858, 1.98, 1.68305),
        (-27.454, 0.16, None),
        (8.422, 2.18, 1.72916),  # 10
        (-7.642, 0.74, 1.84666),
        (4.259, d12, None),
        (15.625, 2.35, 1.84666),
        (-63.767, d14, None),
        (0.0, 0.81, 1.54771),  # 15
        (0.0, 0.57, None),
        (0.0, 0.47, 1.51633),
        (0.0, 0.64, None),  # 18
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

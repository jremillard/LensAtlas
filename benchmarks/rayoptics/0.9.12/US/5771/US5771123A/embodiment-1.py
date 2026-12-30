"""Zoom lens, embodiment 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d19, d24
    1: (0.21, 5.6, 2.17, 1.210736),
    2: (4.36, 1.45, 0.95, 2.425483),
    3: (5.53, 0.28, 2.17, 1.20351),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-3.28284, 0.00112399, -0.000624228, 0.000422206, -5.08736e-05),
    22: (24.3818, 0.0104644, 0.00224937, 0.000153363, 0.0),
}  # fmt: skip


def rows(d5, d11, d19, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (10.64, 0.31, 1.84666),  # 1
        (5.831, 1.2, 1.603112),
        (-544.722, 0.05, None),
        (5.611, 0.75, 1.696797),
        (15.848, d5, None),  # 5
        (12.0, 0.14, 1.772499),
        (1.259, 0.59, None),
        (-3.16, 0.14, 1.696797),
        (3.752, 0.18, None),
        (2.989, 0.38, 1.84666),  # 10
        (23.084, d11, None),
        (0.0, 0.26, None),
        (4.792, 0.99, 1.583126),
        (-2.281, 0.14, 1.834),
        (-4.261, 0.12, None),  # 15
        (0.0, 0.19, 1.523),
        (0.0, 0.71, 1.4165),
        (0.0, 0.19, 1.523),
        (0.0, d19, None),
        (2.917, 0.14, 1.805181),  # 20
        (1.626, 0.81, 1.583126),
        (-7.491, 0.71, None),
        (0.0, 0.82, 1.51633),
        (0.0, d24, None),  # 24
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

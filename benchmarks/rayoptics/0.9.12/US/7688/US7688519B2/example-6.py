"""Zoom lens, 13 elements, 5.96 to 56.29 mm, f/2.88 to 4.33. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d16, d19, d25, d29, d31
    1: (0.89, 11.21, 5.31, 7.28, 6.48, 0.506326),
    2: (8.94, 4.43, 2.98, 13.42, 9.45, 0.509572),
    3: (21.33, 1.59, 0.5, 23.77, 4.43, 0.515161),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (-5545.14, 0.000180276, -3.57488e-06, -2.89965e-08, 8.70855e-10, -2.2323e-12),
    8: (4.44124, 7.32601e-06, 9.77828e-07, -2.28142e-07, 3.12445e-09, 0.0),
    18: (-1.10241, 1.90002e-05, 1.54841e-06, -1.64938e-07, 0.0, 0.0),
    20: (0.492528, -0.000278882, -8.40554e-06, -5.04028e-07, 2.05188e-08, 0.0),
    21: (2.31497, 0.000101149, -4.11221e-06, -4.657e-07, 5.77391e-08, 0.0),
}  # fmt: skip


def rows(d6, d16, d19, d25, d29, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (38.647, 1.3, 1.805181),  # 1
        (24.776, 0.3, None),
        (24.729, 3.85, 1.496999),
        (-1819.468, 0.18, None),
        (25.226, 2.6, 1.603112),  # 5
        (85.013, d6, None),
        (187.241, 0.65, 1.882997),
        (23.495, 0.73, None),
        (54.316, 0.5, 1.804),
        (9.542, 2.0, None),  # 10
        (0.0, 8.8, 1.772499),
        (0.0, 0.09, None),
        (-1809.11, 0.55, 1.772499),
        (8.867, 0.48, None),
        (9.23, 1.25, 1.92286),  # 15
        (17.967, d16, None),
        (0.0, 1.0, None),
        (12.643, 1.0, 1.804),
        (21.424, d19, None),
        (6.54, 2.0, 1.693501),  # 20
        (15.018, 0.3, None),
        (13.969, 0.8, 1.84666),
        (6.103, 1.4, None),
        (25.356, 1.7, 1.603112),
        (-19.863, d25, None),  # 25
        (17.751, 2.2, 1.5924),
        (-20.963, 0.3, None),
        (-24.643, 0.55, 1.92286),
        (-94.323, d29, None),
        (0.0, 2.0, 1.51633),  # 30
        (0.0, d31, None),  # 31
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

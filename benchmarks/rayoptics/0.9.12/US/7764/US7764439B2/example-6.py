"""Zoom lens, 9 elements, 6.58 to 31.96 mm, f/3.02 to 5.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.33  # no value depends on it

POSITIONS = {  # d3, d7, d15, d17
    1: (1.08, 10.06, 2.8, 1.49),
    2: (4.68, 5.62, 1.82, 3.52),
    3: (8.95, 2.76, 2.69, 4.43),
    4: (12.21, 2.19, 6.52, 2.27),
    5: (13.22, 0.7, 10.17, 1.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.462, 1.57936e-05, 1.18959e-05, -4.27812e-07, 6.30369e-09),
    5: (0.0, -0.000743812, -5.73906e-06, -6.46247e-07, -3.83737e-08),
    9: (0.0, -0.00097764, -5.31689e-05, -7.30852e-06, 3.86874e-07),
    10: (-858.8, 0.000233917, 1.30319e-05, -1.13148e-05, 8.11961e-07),
    14: (148.407, -0.00459299, -2.84914e-05, -3.8847e-05, 1.24819e-05),
    15: (0.0, -0.00218686, -3.81331e-08, 4.84203e-05, -4.19607e-06),
    17: (0.0, -0.000143002, -1.669e-05, 1.8076e-07, 3.97325e-09),
}  # fmt: skip


def rows(d3, d7, d15, d17):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (17.082, 0.9, 1.84666),  # 1
        (13.655, 3.4, 1.497),
        (-139.714, d3, None),
        (-17.102, 1.0, 1.8061),
        (4.974, 1.11, None),  # 5
        (8.009, 1.8, 1.92286),
        (22.1, d7, None),
        (0.0, 0.0, None),
        (4.114, 1.5, 1.52249),
        (-78.26, 0.1, None),  # 10
        (13.279, 0.5, 1.6668),
        (3.029, 1.7, 1.60311),
        (-23.913, 1.67, None),
        (-27.589, 0.8, 1.6935),
        (5.047, d15, None),  # 15
        (8.929, 1.8, 1.6228),
        (46.438, d17, None),
        (0.0, 0.53, 1.51633),
        (0.0, 0.6, None),  # 19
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))

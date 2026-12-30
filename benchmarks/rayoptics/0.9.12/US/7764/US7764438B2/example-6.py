"""Zoom lens, 7 elements, 6.72 to 32.89 mm, f/3.14 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.34  # no value depends on it

POSITIONS = {  # d4, d8, d12, d14
    1: (1.133, 9.311, 4.834, 4.397),
    2: (3.735, 6.465, 4.269, 6.25),
    3: (6.231, 4.763, 5.753, 6.24),
    4: (7.193, 2.069, 6.268, 9.045),
    5: (8.581, 0.9, 13.689, 6.106),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.251, 1.61518e-05, -2.76258e-06, 5.76931e-08, -4.7076e-10, 0.0),
    4: (-8.53, 2.03188e-05, -2.21974e-06, 6.85474e-08, -6.52439e-10, 0.0),
    5: (-10.198, -0.000131225, -4.01517e-05, 4.65102e-06, -2.38759e-07, 4.64521e-09),
    6: (-1.32, 0.002197, -0.000154581, 1.3534e-05, -9.33151e-07, 2.68339e-08),
    12: (-4.136, 0.00318369, 0.000313607, -5.48068e-05, 1.02777e-05, 0.0),
    13: (-1978.115, 0.000107093, -0.000107574, 7.45454e-06, -3.42745e-07, 0.0),
    14: (-18.018, -0.000805881, -8.41325e-06, -1.49187e-07, -5.14667e-08, 0.0),
}  # fmt: skip


def rows(d4, d8, d12, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-98.083, 0.8, 2.00069),  # 1
        (28.999, 0.2, None),
        (13.871, 4.0, 1.7432),
        (-18.782, d4, None),
        (-8.08, 0.9, 1.7725),  # 5
        (5.187, 0.946, None),
        (7.496, 1.7, 1.92286),
        (15.803, d8, None),
        (0.0, 0.303, None),
        (4.751, 4.174, 1.72916),  # 10
        (-13.632, 0.7, 1.84666),
        (13.028, d12, None),
        (58.675, 1.9, 1.7432),
        (-31.793, d14, None),
        (0.0, 0.5, 1.54771),  # 15
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.6, None),  # 18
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

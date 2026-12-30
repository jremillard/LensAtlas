"""Zoom lens, 14 elements, 2.75 to 9.47 mm, f/1.36 to 2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.14  # no value depends on it

POSITIONS = {  # d14, d15, d23
    1: (14.07, 13.37, 0.8),
    2: (1.98, 7.35, 6.82),
    3: (2.75, 1.34, 12.83),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    13: (47.4693, -4.37295e-05, -0.00139711, 4.02366e-05, 5.82479e-05, 1.1672e-06, -1.68063e-06, -5.07769e-07, 1.32601e-07, 3.94367e-09, -1.09023e-09, -2.25118e-10, 4.35299e-12, 3.51293e-12, -1.40148e-13, 3.59516e-14, -9.44198e-16, -1.04176e-15, 7.76239e-17),
    14: (-64.2254, -0.000380389, -0.000466923, -0.000207618, 7.98888e-05, 4.10627e-06, -3.38731e-06, -1.59939e-07, 9.53406e-08, 1.57877e-09, 2.82785e-10, -2.87572e-10, -8.16405e-12, 4.35402e-12, -2.17947e-13, -3.03726e-14, 4.52822e-15, 2.05464e-15, -2.61566e-16),
    16: (5.93475, 0.0004936, -0.000657759, 0.000107423, 1.51399e-05, -1.33239e-05, -2.92124e-07, 4.36997e-07, 7.8985e-08, -3.95271e-08, 5.27871e-09, -6.70133e-10, 5.544e-11, 8.95559e-12, -1.87711e-12, -1.26405e-13, 3.92265e-14, 4.95597e-15, -1.01928e-15),
    17: (-581845.0, 0.000672586, 1.93061e-05, 2.85766e-05, 1.53356e-05, -7.23213e-06, 2.42589e-06, -1.05199e-06, 1.08339e-07, 4.01348e-08, -8.71853e-09, 4.05402e-10, -3.11007e-11, -1.30264e-11, 3.04202e-12, 6.03886e-13, -5.54732e-14, -1.87329e-14, 1.86351e-15),
}  # fmt: skip


def rows(d14, d15, d23):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (30.7602, 4.0, 1.7725),  # 1
        (23.6982, 4.5, None),
        (30.7259, 4.0, 1.84666),
        (35.6786, 0.99, None),
        (24.3632, 3.0, 1.72916),  # 5
        (10.3532, 3.87, None),
        (21.5759, 0.8, 1.7725),
        (7.442, 4.32, None),
        (0.0, 0.8, 1.497),
        (14.4378, 0.83, None),  # 10
        (30.7152, 2.39, 1.84666),
        (-24.1549, 0.28, None),
        (-48.1754, 0.8, 1.68893),
        (22.4811, d14, None),
        (0.0, d15, None),  # 15
        (15.9258, 2.01, 1.497),
        (624.943, 0.1, None),
        (20.8428, 0.8, 1.52249),
        (12.9042, 5.16, 1.43875),
        (-10.4681, 0.1, None),  # 20
        (31.9817, 0.8, 1.83481),
        (8.6198, 4.08, 1.43875),
        (-19.3891, d23, None),
        (149.8653, 1.71, 1.43875),
        (-22.257, 1.45, 1.804),  # 25
        (-33.9684, 5.0, None),
        (0.0, 1.5, 1.51633),
        (0.0, 2.01, None),  # 28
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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

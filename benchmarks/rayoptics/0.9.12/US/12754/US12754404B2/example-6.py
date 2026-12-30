"""Zoom lens, 24 elements, 6.5 to 135 mm, f/1.8 to 3.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 28
EPD = 0.33  # no value depends on it

POSITIONS = {  # d11, d19, d22, d27
    1: (0.68, 58.37, 6.14, 0.1),
    2: (35.84, 8.09, 13.16, 8.2),
    3: (56.1, 3.0, 0.07, 6.12),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.0, -3.88538e-07, 1.38805e-10, 2.55862e-14, 9.31507e-18, 0.0, 0.0, 0.0),
    9: (0.0, -1.35128e-06, -4.70579e-10, -3.54412e-12, 7.10965e-15, -6.18795e-18, 2.73136e-21, -4.92221e-25),
    10: (0.0, -8.86143e-07, -3.48567e-10, -2.07946e-12, 3.61558e-15, -2.85289e-18, 1.12335e-21, -1.80823e-25),
    12: (-0.10468, 1.21567e-05, -4.36047e-08, 1.08229e-09, -1.32183e-11, 6.4879e-14, -6.88863e-17, -2.29401e-19),
    23: (-0.962925, -4.37878e-06, 3.49608e-09, -9.13154e-12, 2.2792e-14, -1.74182e-17, 0.0, 0.0),
}  # fmt: skip


def rows(d11, d19, d22, d27):
    """Surfaces 1 to 44: radius (0 is flat), thickness, index."""
    return [
        (1161.973, 3.0, 1.83481),  # 1
        (55.708, 10.48, None),
        (202.598, 2.3, 1.85478),
        (91.753, 10.37, 1.43875),
        (-179.322, 3.82, None),  # 5
        (96.636, 10.91, 1.43387),
        (-127.744, 3.64, None),
        (84.532, 7.63, 1.43875),
        (271.789, 1.35, None),
        (86.189, 6.25, 1.76385),  # 10
        (-526.736, d11, None),
        (452.536, 0.8, 1.95375),
        (14.288, 6.02, None),
        (-34.746, 0.8, 1.883),
        (-342.558, 6.64, 1.89286),  # 15
        (-12.125, 0.6, 1.95375),
        (1468.209, 0.18, None),
        (48.95, 3.77, 1.62),
        (-53.156, d19, None),
        (-29.258, 0.75, 1.713),  # 20
        (68.257, 2.7, 1.8081),
        (-266.726, d22, None),
        (80.582, 5.4, 1.72916),
        (-54.89, 0.21, None),
        (-250.931, 1.1, 1.85478),  # 25
        (40.024, 7.04, 1.78336),
        (-67.274, d27, None),
        (0.0, 2.89, None),
        (265.955, 7.18, 1.72151),
        (-36.469, 0.9, 1.741),  # 30
        (93.872, 35.0, None),
        (57.552, 6.29, 1.7484),
        (-153.418, 3.49, None),
        (-1256.618, 1.0, 1.883),
        (20.318, 9.12, 1.497),  # 35
        (-54.978, 0.35, None),
        (62.438, 4.73, 1.43875),
        (-32.455, 1.0, 2.001),
        (532.156, 0.21, None),
        (44.87, 5.59, 1.50137),  # 40
        (-32.096, 4.0, None),
        (0.0, 33.0, 1.60859),
        (0.0, 13.2, 1.51633),
        (0.0, 5.99, None),  # 44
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))

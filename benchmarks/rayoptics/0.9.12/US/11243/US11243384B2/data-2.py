"""Zoom lens, 16 elements, 15.45 to 33.95 mm, f/2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.77  # no value depends on it

POSITIONS = {  # d8, d17, d21, d30
    1: (33.02, 1.74, 12.57, 14.198633),
    2: (11.64, 8.75, 5.63, 22.803656),
    3: (1.5, 13.68, -1.05, 34.128321),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 1.03175e-05, -1.2956e-08, 4.11111e-11, -9.34836e-14, 1.24758e-16, -9.23542e-20, 3.05105e-23),
    2: (-1.00663, -4.64102e-06, 4.20921e-09, -8.92908e-11, 6.5729e-13, -2.13101e-15, 2.10007e-18, 0.0),
    3: (0.0, -2.13702e-05, -5.96203e-08, 9.2587e-10, -3.11697e-12, 4.52311e-15, -2.37962e-18, -2.27694e-22),
    4: (0.0, -3.29313e-06, -4.28221e-08, 1.13303e-09, -4.56784e-12, 9.71728e-15, -8.55924e-18, 0.0),
    27: (0.0, -8.10008e-05, 2.57535e-07, -1.40514e-09, 1.1326e-11, -5.30354e-14, 1.4681e-16, -2.14346e-19),
    28: (0.0, -6.02918e-05, 2.33866e-07, -4.55043e-10, 2.07519e-12, -4.58917e-15, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d17, d21, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (3000.0, 2.0, 1.76385),  # 1
        (19.65, 10.4, None),
        (-3000.0, 1.7, 1.854),
        (97.522, 6.08, None),
        (-52.452, 1.1, 1.53775),  # 5
        (89.001, 0.15, None),
        (54.015, 4.64, 2.00069),
        (-602.659, d8, None),
        (59.323, 3.01, 1.84666),
        (-459.055, 0.15, None),  # 10
        (62.652, 1.04, 1.92286),
        (21.504, 5.42, 1.61293),
        (174.715, 7.78, None),
        (0.0, 6.16, None),
        (30.426, 1.25, 2.0509),  # 15
        (22.569, 9.57, 1.497),
        (-50.669, d17, None),
        (-57.943, 4.21, 1.92286),
        (-21.964, 1.0, 1.834),
        (144.153, 3.29, None),  # 20
        (0.0, d21, None),
        (27.65, 11.56, 1.43875),
        (-54.959, 0.15, None),
        (38.95, 10.98, 1.53775),
        (-28.847, 1.23, 2.0509),  # 25
        (85.5, 4.8, None),
        (-117.476, 1.5, 1.854),
        (-1000.0, 0.15, None),
        (66.737, 3.39, 1.95906),
        (322.582, d30, None),  # 30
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

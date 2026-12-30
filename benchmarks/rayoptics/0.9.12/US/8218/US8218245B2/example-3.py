"""Zoom lens, 16 elements, 14.28 to 147.00 mm, f/3.64 to 5.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.71  # no value depends on it

POSITIONS = {  # d6, d15, d21, d28
    1: (1.98, 19.82, 11.42, 0.68),
    2: (15.69, 11.88, 6.73, 11.36),
    3: (31.57, 7.17, 3.74, 23.77),
    4: (42.7, 3.46, 1.53, 41.71),
    5: (58.71, 0.67, 1.0, 44.12),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-99.589, 3.84229e-05, -1.00234e-07, 3.42734e-10, -3.08633e-13),
    22: (-0.41, -2.51348e-05, -1.8793e-07, 1.09632e-09, -2.41077e-12),
    23: (0.921, -1.0955e-05, -1.7721e-07, 1.69378e-09, -4.47773e-12),
    28: (13.187, 2.29188e-05, 7.74416e-09, -7.09982e-10, -7.88007e-12),
}  # fmt: skip


def rows(d6, d15, d21, d28):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (102.239, 2.65, 1.85026),  # 1
        (60.469, 0.44, None),
        (62.839, 6.3, 1.497),
        (-5475.194, 0.2, None),
        (53.62, 5.4, 1.497),  # 5
        (291.069, d6, None),
        (2010.515, 0.08, 1.5194),
        (100.887, 1.4, 1.883),
        (13.434, 5.9, None),
        (-28.783, 1.05, 1.6968),  # 10
        (13.498, 0.01, 1.56384),
        (13.498, 6.0, 1.79504),
        (-39.705, 1.87, None),
        (-15.375, 1.0, 1.6779),
        (-27.19, d15, None),  # 15
        (0.0, 1.94, None),
        (28.982, 3.1, 1.497),
        (-66.731, 0.2, None),
        (35.615, 4.67, 1.58313),
        (-18.545, 1.0, 1.804),  # 20
        (43.986, d21, None),
        (19.53, 4.1, 1.497),
        (-48.815, 2.1, None),
        (-50.523, 1.69, 1.51633),
        (-30.895, 0.22, None),  # 25
        (88.144, 1.0, 1.788),
        (12.117, 5.5, 1.51633),
        (-260.135, d28, None),
        (0.0, 4.57, 1.51633),
        (0.0, 31.02, None),  # 30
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
out["bf_5"] = focus(lens)
print(json.dumps(out))

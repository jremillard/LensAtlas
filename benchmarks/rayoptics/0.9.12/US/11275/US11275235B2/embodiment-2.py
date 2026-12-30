"""Zoom lens, 25 elements, 16.51 to 68 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26
EPD = 0.83  # no value depends on it

POSITIONS = {  # d13, d15, d22, d25
    1: (1.0, 1.0, 33.64, 19.51),
    2: (14.48, 17.8, 6.01, 16.85),
    3: (21.75, 26.84, 5.56, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, -6.41202e-08, 1.06448e-09, 5.16489e-13, -8.76369e-15, 1.77536e-17, -1.54399e-20, 5.09673e-24),
    8: (0.0, 9.73656e-07, 3.11807e-10, -9.73514e-13, -1.62248e-15, 3.53177e-18, -1.79583e-21, 4.47895e-26),
    16: (0.0, 3.10009e-06, -9.25439e-09, 5.09765e-11, -2.73174e-13, 4.24813e-16, 0.0, 0.0),
    27: (0.0, -7.05661e-07, 5.35314e-10, -5.5407e-12, 1.51605e-14, -2.09656e-17, 0.0, 0.0),
}  # fmt: skip


def rows(d13, d15, d22, d25):
    """Surfaces 1 to 44: radius (0 is flat), thickness, index."""
    return [
        (79.925, 3.0, 2.00069),  # 1
        (29.412, 17.71, None),
        (-59.718, 2.0, 1.816),
        (-1969.801, 0.05, None),
        (70.018, 4.37, 1.95906),  # 5
        (162.941, 3.0, None),
        (81.749, 9.42, 1.43875),
        (-94.24, 4.33, None),
        (361.439, 1.47, 1.85896),
        (38.251, 12.96, 1.497),  # 10
        (-128.293, 0.08, None),
        (85.15, 6.95, 2.0033),
        (-177.689, d13, None),
        (-354.221, 3.0, 1.43875),
        (-89.785, d15, None),  # 15
        (48.235, 0.92, 1.816),
        (18.543, 8.95, None),
        (-23.391, 0.7, 1.53775),
        (376.255, 2.0, None),
        (127.613, 0.7, 1.89286),  # 20
        (22.214, 6.02, 1.963),
        (-87.849, d22, None),
        (-26.041, 0.7, 1.9165),
        (-103.989, 3.0, 1.92286),
        (-40.38, d25, None),  # 25
        (0.0, 1.01, None),
        (101.959, 3.71, 1.883),
        (-106.955, 0.13, None),
        (24.993, 9.61, 1.51823),
        (-44.748, 1.27, 1.816),  # 30
        (117.14, 0.5, None),
        (28.565, 7.5, 1.43875),
        (-78.395, 0.5, None),
        (28.973, 0.73, 1.9165),
        (13.884, 6.1, 1.43875),  # 35
        (85.117, 4.5, None),
        (-37.241, 4.47, 1.43875),
        (-13.384, 1.33, 2.0033),
        (79.484, 1.0, None),
        (68.068, 1.2, 1.95906),  # 40
        (29.684, 5.06, 1.43875),
        (-31.345, 0.5, None),
        (96.098, 3.0, 1.95906),
        (-93.862, 24.4, None),  # 44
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

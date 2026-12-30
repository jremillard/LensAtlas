"""Zoom lens, 14 elements, 24.73 to 67.9 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d14, d20, d22, d26
    1: (47.21, 2.31, 3.04, 5.66, 1.0, 17.980981),
    2: (20.08, 3.62, 4.66, 13.51, 4.31, 23.541845),
    3: (1.87, 7.27, 9.73, 20.32, 2.35, 49.539663),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, 1.82796e-05, -1.00088e-08, 3.63703e-09, 0.0),
    26: (0.0, -9.86288e-07, -7.24709e-09, 1.518e-11, -2.49306e-14),
}  # fmt: skip


def rows(d5, d10, d14, d20, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (68.266, 2.39, 1.64),  # 1
        (29.107, 9.86, None),
        (264.535, 2.0, 1.741),
        (32.81, 3.47, 1.8081),
        (46.34, d5, None),  # 5
        (25.785, 1.42, 1.874),
        (14.338, 8.1, 1.816),
        (1007.907, 0.1, None),
        (30.438, 1.96, 1.8515),
        (74.386, d10, None),  # 10
        (132.839, 1.02, 1.62004),
        (10.991, 0.96, None),
        (11.082, 1.41, 1.5927),
        (13.218, d14, None),
        (0.0, 0.1, None),  # 15
        (23.347, 1.99, 1.43875),
        (144.378, 6.81, None),
        (-32.719, 1.12, 1.741),
        (30.669, 5.87, 1.43875),
        (-16.279, d20, None),  # 20
        (40.424, 6.49, 1.59522),
        (-79.771, d22, None),
        (133.562, 1.09, 1.734),
        (24.165, 8.11, None),
        (56.743, 4.14, 1.874),  # 25
        (536.125, d26, None),  # 26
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

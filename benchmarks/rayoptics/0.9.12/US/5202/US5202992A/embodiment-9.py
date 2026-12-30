"""Zoom lens, 13 elements, 7.2 to 41.18 mm, f/1.84 to 2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 0.36  # no value depends on it

POSITIONS = {  # d5, d10, d14, d19, d23
    1: (0.7, 17.2, 4.84, 4.41, 2.05),
    2: (8.97, 8.93, 3.39, 5.86, 2.056108),
    3: (15.47, 2.43, 7.34, 1.91, 1.968598),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (7.5126, 0.00020172, 1.0229e-06, 0.0),
    21: (1.9266, 0.00019815, -2.4663e-06, -4.8691e-09),
}  # fmt: skip


def rows(d5, d10, d14, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (69.965, 0.8, 1.80518),  # 1
        (23.553, 3.9, 1.58913),
        (-58.127, 0.2, None),
        (17.97, 2.6, 1.62299),
        (44.82, d5, None),  # 5
        (24.851, 0.65, 1.713),
        (7.816, 2.5, None),
        (-10.397, 0.6, 1.6968),
        (10.409, 1.7, 1.84666),
        (228.942, d10, None),  # 10
        (9.295, 2.2, 1.6968),
        (14.546, 0.5, None),
        (20.219, 1.6, 1.492),
        (20.076, d14, None),
        (29.002, 1.8, 1.7725),  # 15
        (-99.26, 0.2, None),
        (20.583, 0.8, 1.84666),
        (7.335, 3.4, 1.713),
        (-50.007, d19, None),
        (-20.0, 1.8, 1.492),  # 20
        (-17.36, 1.7, None),
        (0.0, 4.9, 1.51633),
        (0.0, d23, None),  # 23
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

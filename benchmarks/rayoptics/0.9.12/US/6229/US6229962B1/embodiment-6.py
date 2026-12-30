"""Zoom lens, 11 elements, 6 to 48.007 mm, f/2.2 to 3.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d13, d16, d21
    1: (1.0, 17.96, 5.12, 18.52),
    2: (17.02, 2.2, 2.23, 28.78),
    3: (31.31, 2.0, 1.0, 27.21),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, 3.6431e-05, 2.17056e-06, -3.36174e-08, 8.9287e-10),
    18: (0.0, 0.000152562, 2.4734e-06, -3.58281e-08, 1.13356e-09),
}  # fmt: skip


def rows(d5, d13, d16, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (139.643, 2.73, 1.80518),  # 1
        (34.6, 9.0, 1.60311),
        (-808.428, 0.1, None),
        (36.558, 5.0, 1.834),
        (129.624, d5, None),  # 5
        (42.204, 1.5, 1.7725),
        (8.933, 6.3, None),
        (-34.748, 1.0, 1.816),
        (40.499, 0.1, None),
        (16.062, 4.8, 1.84666),  # 10
        (-24.973, 0.5, None),
        (-19.0, 1.5, 1.7725),
        (27.778, d13, None),
        (0.0, 2.0, None),
        (-14.539, 1.0, 1.84666),  # 15
        (-27.909, d16, None),
        (18.068, 4.38, 1.52542),
        (-21.242, 7.25, None),
        (32.463, 1.0, 1.84666),
        (13.389, 5.0, 1.60311),  # 20
        (-21.641, d21, None),  # 21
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

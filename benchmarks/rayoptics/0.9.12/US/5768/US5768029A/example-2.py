"""Zoom lens, 12 elements, 25.3 to 99.8 mm, f/4.66 to 5.74. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d18, d24
    1: (1.0, 18.9434, 4.3238, 31.988),
    2: (14.694, 8.4253, 2.0731, 46.041),
    3: (31.3743, 1.3056, 1.0, 60.285),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, 1.4917e-05, 2.7749e-08, 8.7978e-10, -3.9144e-12),
    21: (0.0, -6.9985e-05, -3.2036e-07, 1.4339e-09, -2.2565e-11),
}  # fmt: skip


def rows(d5, d11, d18, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (0.0, 2.4, 1.84666),  # 1
        (115.3975, 4.856, 1.6968),
        (-172.0825, 0.2, None),
        (49.7631, 3.81, 1.6968),
        (111.1101, d5, None),  # 5
        (78.9502, 1.2, 1.7725),
        (16.1844, 6.586, None),
        (-22.881, 1.2, 1.7725),
        (51.3956, 0.2, None),
        (39.9198, 2.484, 1.84666),  # 10
        (-66.3029, d11, None),
        (0.0, 1.0, None),
        (23.2661, 2.775, 1.60311),
        (-240.7362, 0.2, None),
        (21.8362, 2.674, 1.497),  # 15
        (868.045, 2.241, None),
        (-20.5162, 1.2, 1.80518),
        (-127.4413, d18, None),
        (45.4069, 3.074, 1.67003),
        (-28.783, 3.494, None),  # 20
        (110.1787, 1.2, 1.7859),
        (20.1863, 0.282, None),
        (16.0292, 1.992, 1.48749),
        (22.0705, d24, None),  # 24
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

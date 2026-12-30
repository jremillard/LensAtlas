"""Zoom lens, 17 elements, 19.057 to 269.059 mm, f/3.59 to 6.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.95  # no value depends on it

POSITIONS = {  # d5, d13, d19, d22, d27, d30
    1: (2.158, 32.521, 1.576, 6.386, 1.943, 31.822878),
    2: (35.844, 8.612, 4.928, 3.034, 7.494, 53.449851),
    3: (73.729, 1.313, 5.6, 2.362, 1.976, 87.143204),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    14: (0.0, 1.6341e-06, 2.943e-07, -3.5204e-09, 3.7147e-11, -7.148e-14),
    15: (0.0, 2.8177e-05, 2.6988e-07, -2.2911e-09, 2.3974e-11, 0.0),
    22: (0.0, -8.3087e-06, 1.3547e-08, -8.2567e-10, 5.4411e-12, 0.0),
}  # fmt: skip


def rows(d5, d13, d19, d22, d27, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (120.998, 1.576, 1.84666),  # 1
        (82.224, 8.852, 1.48749),
        (-1107.516, 0.131, None),
        (71.484, 6.658, 1.497),
        (254.724, d5, None),  # 5
        (64.68, 1.182, 1.8042),
        (15.804, 8.544, None),
        (-36.258, 1.182, 1.8042),
        (80.644, 0.131, None),
        (33.853, 5.397, 1.84666),  # 10
        (-44.723, 2.089, None),
        (-25.481, 1.182, 1.7725),
        (-802.816, d13, None),
        (23.331, 3.459, 1.58313),
        (513.593, 2.341, None),  # 15
        (0.0, 2.869, None),
        (68.825, 1.182, 1.84666),
        (22.104, 5.658, 1.497),
        (-28.02, d19, None),
        (-119.82, 1.182, 1.7725),  # 20
        (14.104, 3.672, 1.68893),
        (58.156, d22, None),
        (233.021, 2.813, 1.72342),
        (-36.83, 0.411, None),
        (22.636, 5.107, 1.48749),  # 25
        (-33.43, 1.313, 1.84666),
        (-548.732, d27, None),
        (262.814, 2.006, 1.80518),
        (-55.224, 1.182, 1.7725),
        (30.964, d30, None),  # 30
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

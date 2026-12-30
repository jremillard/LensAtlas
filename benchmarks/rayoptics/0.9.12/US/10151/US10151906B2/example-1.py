"""Projection lens with an image inside, 20 elements, 5.5249 mm, f/1.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 29
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-2.439937803, 0.001123214139, 1.924617974e-05, -4.440371203e-06, 1.839758741e-07, -2.58318633e-09, -4.040341821e-11, 1.85986539e-12, -1.544548967e-14, -1.045014496e-16, -3.613593417e-18, 1.845868831e-19, -2.031380828e-21, 2.166989085e-24, 5.371533698e-26),
    2: (-54.96055503, 0.001396979351, -0.0001164422903, 1.024898023e-05, -5.240500564e-07, 1.411921712e-08, -2.917684458e-10, 6.260386846e-12, 7.135256147e-14, -4.894209992e-15, -3.629607889e-16, 2.604977959e-17, -6.45554104e-19, 7.408919629e-21, -3.331392118e-23),
    5: (0.0, 0.0, 5.59924851e-06, 0.0, -7.151673979e-10, 0.0, 1.092944737e-13, 0.0, -2.52399383e-17, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    19: (-55.75802775, -0.0001237327217, 0.0002809228669, -1.42837938e-05, -7.705661125e-06, 1.225578666e-06, -7.411692956e-08, 8.690858761e-10, 1.947947464e-10, -2.940432133e-11, 1.537092689e-12, 1.860589679e-13, -2.817544114e-14, 1.306125165e-15, -2.106808538e-17),
    20: (-4.665864891, 0.0003748228938, -0.0001447913287, 3.857355814e-05, -3.251212029e-07, -1.586723677e-06, 2.197641701e-07, -1.354723857e-09, -1.770373594e-09, 9.420329024e-11, 5.413424061e-12, -4.940094629e-13, -9.035486811e-15, 1.650877004e-15, -3.868873801e-17),
    21: (0.0, 0.0, -5.182533356e-06, 0.0, -4.482274241e-10, 0.0, 3.970229457e-13, 0.0, 1.936194201e-16, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-19.5746, 4.5008, 1.53158),  # 1
    (-54.408, 9.4991, None),
    (55.3474, 2.4991, 1.83481),
    (24.0767, 10.2533, None),
    (0.0, 1.7991, 1.713),  # 5
    (16.0184, 14.6346, None),
    (-24.5128, 1.3994, 1.60311),
    (0.0, 3.9826, None),
    (-66.8335, 5.8246, 1.90366),
    (-35.3119, 2.4991, None),  # 10
    (57.8465, 4.1218, 1.90366),
    (-267.3605, 34.6233, None),
    (107.9692, 6.4503, 1.497),
    (-42.9457, 0.199, None),
    (32.3377, 12.3699, 1.59282),  # 15
    (-28.169, 1.3507, 1.80518),
    (28.169, 10.7505, 1.497),
    (-46.6364, 6.4687, None),
    (29.9708, 3.9992, 1.491),
    (40.5043, 32.8004, None),  # 20
    (326.6305, 10.4498, 1.70154),
    (-33.4253, 19.9991, None),
    (209.1464, 9.8135, 1.83481),
    (-31.5502, 2.0992, 1.89286),
    (-56.6556, 11.0009, None),  # 25
    (34.167, 1.4997, 1.69895),
    (17.4857, 1.7876, None),
    (30.622, 3.3355, 1.7725),
    (93.4301, 13.346, None),
    (-15.9721, 0.999, 1.80518),  # 30
    (41.1047, 6.0591, 1.59282),
    (-26.9557, 0.1991, None),
    (1151.369, 7.5632, 1.59282),
    (-24.5784, 6.3283, None),
    (95.3771, 5.7573, 1.89286),  # 35
    (-76.711, 14.0117, None),
    (0.0, 32.3, 1.51633),
    (0.0, -0.008155074, None),  # 38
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
lens = build(ROWS)
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
print(json.dumps(out))

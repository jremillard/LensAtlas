"""Zoom lens, 17 elements, 18.366 to 247.941 mm, f/3.6 to 6.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.92  # no value depends on it

POSITIONS = {  # d5, d13, d23, d28, d32, d34
    1: (0.9, 44.713, 11.185, 3.245, 34.996, 1.99816),
    2: (33.799, 17.634, 6.816, 4.848, 63.954, 1.99926),
    3: (63.266, 3.566, 4.357, 1.97, 86.941, 1.99241),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    23: (0.0, 1.288744e-05, -1.078292e-05, 6.382901e-07, -2.635804e-08, -2.463874e-09, 9.303492e-11, 1.836592e-11, -5.521081e-13, -1.31255e-14, -1.649716e-15, -1.438455e-16, -6.585779e-18, -4.147342e-19, 1.147946e-19),
    24: (0.0, 2.647809e-05, -1.725827e-05, -2.955264e-07, 1.88439e-07, -2.498717e-08, 1.241227e-09, -4.496962e-13, -1.39462e-12, -2.307759e-15, -2.136162e-16, -1.859723e-17, -1.56805e-18, -2.121945e-20, 8.062655e-21),
    25: (0.0, 1.085607e-05, 4.339778e-07, 7.445503e-09, -7.830304e-10, -1.006144e-10, -7.050127e-12, -3.044782e-13, 3.515842e-15, 5.035691e-16, 3.668331e-17, 1.097923e-18, -1.859078e-19, -2.30961e-19, -3.078231e-20),
    31: (0.0, -7.403052e-06, -1.719981e-07, -3.195104e-07, -4.172605e-09, 2.599459e-09, 7.428064e-11, -2.634935e-11, 1.038713e-12, -4.914561e-15, -5.118335e-16, -5.040249e-17, -4.774574e-18, -5.390733e-19, -4.101269e-20),
    32: (0.0, -1.039624e-07, -1.241135e-07, -6.411543e-09, -7.019777e-10, -6.791905e-11, -5.57919e-12, -4.226272e-13, -3.175412e-14, -2.523663e-15, -2.219919e-16, -2.1633e-17, -2.263951e-18, -6.968129e-19, -8.19858e-20),
}  # fmt: skip


def rows(d5, d13, d23, d28, d32, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (84.9463, 1.95, 1.84661),  # 1
        (62.2446, 8.693, 1.497),
        (0.0, 0.1, None),
        (68.3452, 4.363, 1.603),
        (153.8323, d5, None),  # 5
        (89.212, 1.35, 1.883),
        (18.2963, 8.233, None),
        (-58.1632, 1.0, 1.883),
        (67.7426, 0.948, None),
        (37.5173, 6.506, 1.84661),  # 10
        (-38.5206, 0.408, None),
        (-33.7911, 1.0, 1.7725),
        (99.4178, d13, None),
        (0.0, 1.0, None),
        (33.6716, 3.293, 1.51742),  # 15
        (-58.3051, 0.1, None),
        (28.2935, 4.126, 1.497),
        (-31.9738, 0.9, 1.834),
        (127.3405, 2.569, None),
        (-68.3981, 2.272, 1.84661),  # 20
        (-26.8082, 0.886, None),
        (-24.8406, 1.5, 1.80348),
        (62.6811, d23, None),
        (49.8918, 4.452, 1.5156),
        (-42.8733, 0.1, None),  # 25
        (53.2553, 1.0, 1.80518),
        (23.3404, 5.973, 1.51823),
        (-46.7603, d28, None),
        (-81.9572, 2.357, 1.80518),
        (-34.7267, 1.493, None),  # 30
        (-38.2183, 1.5, 1.80348),
        (179.9979, d32, None),
        (0.0, 4.9, 1.5168),
        (0.0, d34, None),  # 34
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

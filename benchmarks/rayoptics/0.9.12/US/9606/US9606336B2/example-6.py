"""Zoom lens, 26 elements, 14.503 to 34.808 mm, f/2.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 29
EPD = 0.73  # no value depends on it

POSITIONS = {  # d9, d15, d19, d23, d25, d28
    1: (1.999, 3.72, 1.5, 3.097, 31.053, 21.337),
    2: (1.999, 3.72, 31.951, 3.968, 8.441, 12.628),
    3: (1.999, 3.72, 47.943, 2.812, 4.417, 1.816),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (0.0, -7.36624463e-06, 6.48233272e-06, -7.39213084e-08, -1.96775959e-09, 1.87763145e-11, 1.1944393e-12, 1.64603963e-16, -3.50236069e-16, -2.53695199e-18, -4.38860761e-21, -1.40947481e-22, 1.29050477e-23, 5.05727148e-25, 8.41600054e-27, 1.65092551e-28, -8.29887329e-31, -8.12713794e-32, -1.81223806e-33),
    3: (0.0, 0.0, -4.10988571e-06, 0.0, -1.21995779e-09, 0.0, 1.59589857e-11, 0.0, -5.4926608e-14, 0.0, 1.1655989e-16, 0.0, -1.54783593e-19, 0.0, 1.23414774e-22, 0.0, -5.23355121e-26, 0.0, 8.61685265e-30),
}  # fmt: skip


def rows(d9, d15, d19, d23, d25, d28):
    """Surfaces 1 to 47: radius (0 is flat), thickness, index."""
    return [
        (833.2049, 4.2, 1.58313),  # 1
        (31.7636, 17.9002, None),
        (127.691, 3.0, 1.72916),
        (34.3126, 14.6813, None),
        (-69.9234, 2.0609, 1.651),  # 5
        (45.566, 9.2669, 1.8061),
        (578.7597, 2.3162, None),
        (93.6917, 7.8281, 1.51742),
        (-256.4813, d9, None),
        (0.0, 11.3461, 1.51742),  # 10
        (-44.76, 3.0, 1.80518),
        (-73.1209, 0.1503, None),
        (96.2962, 2.42, 1.883),
        (46.81, 12.4094, 1.497),
        (-180.2152, d15, None),  # 15
        (951.658, 6.3106, 1.497),
        (-77.2853, 0.1509, None),
        (163.9945, 3.0654, 1.51633),
        (0.0, d19, None),
        (57.6292, 2.0006, 1.80519),  # 20
        (37.7564, 5.0473, None),
        (-146.0915, 1.2, 1.62041),
        (41.6554, d23, None),
        (54.8186, 3.0165, 1.78472),
        (265.6294, d25, None),  # 25
        (-43.8649, 1.2, 1.603),
        (56.33, 3.0813, 1.8),
        (-477.8065, d28, None),
        (0.0, 1.3, None),
        (83.3692, 2.1698, 1.80518),  # 30
        (633.21, 2.1715, 1.804),
        (-187.0891, 6.3158, None),
        (36.637, 6.9118, 1.618),
        (-36.637, 1.2, 1.90366),
        (63.4913, 12.4536, None),  # 35
        (218.6049, 3.7518, 1.84139),
        (-45.5768, 0.3017, None),
        (31.9703, 5.6143, 1.497),
        (-61.677, 1.2, 1.91082),
        (26.9714, 1.6352, None),  # 40
        (33.2963, 7.2686, 1.51633),
        (-26.32, 1.2, 1.91082),
        (122.8536, 0.2203, None),
        (59.1966, 4.9714, 1.51633),
        (-46.6277, 37.643, None),  # 45
        (0.0, 2.3, 1.51633),
        (0.0, 5.796, None),  # 47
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

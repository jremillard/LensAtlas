"""Zoom lens, 18 elements, 24.72 to 131 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 435.8  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d20, d25, d28, d32
    1: (0.7, 18.75, 8.43, 1.8, 15.03, 13.502329),
    2: (28.53, 8.29, 4.49, 1.79, 21.11, 25.493892),
    3: (53.13, 2.5, 1.0, 1.5, 31.32, 31.760926),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -1.42814e-06, 4.56859e-08, -1.41731e-10, 1.88542e-13),
    7: (0.0, -5.94471e-06, 4.51548e-08, 0.0, 0.0),
    17: (0.0, 2.00066e-06, -1.04974e-08, 1.91606e-12, -6.47401e-14),
    25: (0.0, 1.87555e-05, 1.45857e-08, -8.18426e-11, 5.26187e-13),
    28: (0.0, -1.3446e-06, -8.69731e-09, 6.53417e-11, -2.51887e-13),
}  # fmt: skip


def rows(d5, d12, d20, d25, d28, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (234.0, 2.1, 1.8081),  # 1
        (102.222, 5.39, 1.6516),
        (1002.275, 0.15, None),
        (70.728, 5.94, 1.6516),
        (263.788, d5, None),  # 5
        (53.891, 1.5, 1.91082),
        (17.511, 7.24, None),
        (-89.151, 1.2, 1.83481),
        (18.308, 6.18, 1.92119),
        (-113.117, 1.99, None),  # 10
        (-25.28, 1.2, 1.62041),
        (-198.845, d12, None),
        (0.0, 0.39, None),
        (27.08, 5.79, 1.53775),
        (-119.898, 0.15, None),  # 15
        (37.308, 3.51, 1.76802),
        (733.132, 3.46, None),
        (-44.437, 1.2, 1.91082),
        (18.367, 7.05, 1.64766),
        (-536.395, d20, None),  # 20
        (28.116, 5.56, 1.59522),
        (-137.421, 0.15, None),
        (31.02, 1.1, 2.001),
        (17.46, 7.68, 1.58313),
        (-100.096, d25, None),  # 25
        (-527.022, 2.91, 2.001),
        (-42.249, 1.5, 1.854),
        (60.01, d28, None),
        (-18.813, 1.4, 1.7725),
        (-47.244, 0.15, None),  # 30
        (124.255, 4.4, 1.76182),
        (-93.259, d32, None),  # 32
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

"""Zoom lens, 18 elements, 18.382 to 229.769 mm, f/3.62 to 6.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.92  # no value depends on it

POSITIONS = {  # d5, d13, d23, d28, d32, d34
    1: (0.999, 42.746, 11.516, 1.951, 35.49, 1.99697),
    2: (31.879, 17.373, 5.965, 3.394, 64.031, 1.99497),
    3: (61.061, 4.203, 3.499, 1.885, 78.012, 1.9953),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14
    8: (0.464546, 0.0, 2.212057e-06, 0.0, -8.50932e-09, 0.0, 1.827402e-11, 0.0, -1.356278e-13, 0.0, 0.0, 0.0, 0.0),
    20: (0.0, -6.784837e-06, 1.073941e-05, -6.120021e-07, 2.983909e-08, 2.765409e-09, -7.300686e-11, -1.7542e-11, 5.200665e-13, 4.577131e-17, -1.519797e-16, -5.440776e-17, -1.137249e-17),
    24: (0.0, 2.196427e-05, -1.784348e-05, -3.189917e-07, 1.875408e-07, -2.50135e-08, 1.241716e-09, -2.534825e-13, -1.369651e-12, 2.121105e-16, 1.643937e-17, 1.428068e-18, 1.494776e-19),
    25: (0.0, 1.19566e-05, 8.656127e-07, 2.476411e-08, -4.076491e-11, -6.934857e-11, -6.189639e-12, -3.333725e-13, -3.716054e-15, -2.243534e-16, -1.434839e-17, -9.633478e-19, -8.031938e-20),
    31: (0.0, -1.149323e-05, -3.692099e-07, -3.237427e-07, -4.237706e-09, 2.612386e-09, 7.725014e-11, -2.592973e-11, 1.087591e-12, 2.093262e-16, -8.26962e-18, -2.966776e-18, -4.355006e-19),
    32: (0.0, -1.143922e-06, 8.049956e-10, -3.487018e-10, -1.612101e-10, -2.141371e-11, -1.924803e-12, -1.269553e-13, -4.597426e-15, 3.219858e-16, 9.836844e-17, 1.4943e-17, 1.856954e-18),
}  # fmt: skip


def rows(d5, d13, d23, d28, d32, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (86.1227, 1.65, 1.84661),  # 1
        (62.0701, 9.553, 1.497),
        (-4250.8858, 0.2, None),
        (69.0201, 5.134, 1.618),
        (173.7706, d5, None),  # 5
        (143.9195, 1.25, 1.883),
        (17.9097, 8.359, None),
        (-54.1875, 0.2, 1.52771),
        (-52.5929, 1.0, 1.804),
        (61.2864, 1.229, None),  # 10
        (38.6886, 5.875, 1.84661),
        (-38.4723, 1.01, 1.804),
        (99.9343, d13, None),
        (0.0, 1.0, None),
        (32.7747, 3.5, 1.54814),  # 15
        (-52.119, 1.172, None),
        (28.6007, 4.608, 1.497),
        (-31.7142, 1.0, 1.90366),
        (247.963, 2.532, None),
        (-62.9067, 1.5, 1.80348),  # 20
        (24.4096, 1.0, None),
        (26.9299, 2.518, 1.84661),
        (65.649, d23, None),
        (49.2954, 4.978, 1.5156),
        (-44.8007, 1.459, None),  # 25
        (47.4064, 0.9, 1.84661),
        (23.0755, 6.115, 1.5168),
        (-45.916, d28, None),
        (-225.5534, 2.848, 1.84661),
        (-35.6067, 0.5, None),  # 30
        (-39.1114, 1.5, 1.80348),
        (54.4009, d32, None),
        (0.0, 3.7, 1.5168),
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

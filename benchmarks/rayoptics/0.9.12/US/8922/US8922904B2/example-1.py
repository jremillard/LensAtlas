"""Zoom lens, 17 elements, 18.384 to 248.19 mm, f/3.6 to 6.49. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.92  # no value depends on it

POSITIONS = {  # d5, d13, d23, d28, d32, d34
    1: (0.95, 42.834, 12.578, 2.153, 35.505, 1.99985),
    2: (32.298, 15.932, 6.213, 3.937, 66.444, 1.99553),
    3: (66.596, 3.617, 3.622, 1.901, 82.661, 2.00202),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    20: (0.0, -6.660863e-06, 1.068409e-05, -6.114474e-07, 3.008719e-08, 2.785752e-09, -7.18771e-11, -1.749371e-11, 5.214071e-13, -9.928876e-17, -1.891767e-16, -6.521684e-17, -1.390141e-17, -1.71454e-18, -2.682522e-19),
    24: (0.0, 2.113073e-05, -1.787018e-05, -3.133994e-07, 1.883512e-07, -2.494012e-08, 1.247161e-09, 9.724427e-14, -1.35045e-12, 9.672666e-16, 1.223378e-17, -4.164422e-18, -7.285136e-19, 7.231878e-20, 4.23568e-21),
    25: (0.0, 1.195308e-05, 9.213718e-07, 2.202715e-08, -6.561077e-10, -1.302087e-10, -1.087276e-11, -6.432469e-13, -2.148723e-14, -1.039705e-15, -3.166091e-17, 1.29446e-18, 3.747765e-19, 8.21661e-20, 9.394894e-21),
    29: (0.0, 6.668667e-07, -1.182857e-07, -9.254225e-09, -4.950193e-10, -1.901654e-11, -1.551834e-13, 7.11864e-14, 1.063682e-14, 1.136476e-15, 1.069028e-16, 9.376248e-18, 7.834346e-19, 2.319643e-19, 1.74756e-20),
    30: (0.0, 1.051388e-05, -3.423284e-06, 7.184053e-07, -1.06563e-08, -4.565539e-09, -1.629647e-11, 4.500121e-11, -1.679259e-12, 1.043516e-15, 7.735059e-17, 6.733229e-18, 6.654046e-19, 2.466336e-19, 2.657868e-20),
}  # fmt: skip


def rows(d5, d13, d23, d28, d32, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (85.7554, 1.95, 1.84661),  # 1
        (62.5697, 9.119, 1.497),
        (-31126.9375, 0.1, None),
        (77.2118, 4.299, 1.618),
        (186.7731, d5, None),  # 5
        (108.0235, 1.35, 1.883),
        (18.6071, 8.337, None),
        (-55.896, 1.0, 1.883),
        (66.9403, 0.7, None),
        (37.4987, 6.589, 1.84661),  # 10
        (-38.9747, 0.362, None),
        (-34.0881, 1.0, 1.755),
        (105.4506, d13, None),
        (0.0, 1.0, None),
        (33.7005, 3.568, 1.56732),  # 15
        (-52.6106, 0.363, None),
        (28.4699, 4.073, 1.497),
        (-32.0211, 0.9, 1.90366),
        (211.4451, 2.505, None),
        (-67.2274, 1.5, 1.80348),  # 20
        (24.5327, 1.041, None),
        (27.2898, 2.358, 1.84661),
        (69.3194, d23, None),
        (49.035, 4.377, 1.5156),
        (-43.0727, 0.169, None),  # 25
        (46.1728, 1.0, 1.84661),
        (22.9572, 6.496, 1.5168),
        (-48.8859, d28, None),
        (85.0541, 1.5, 1.80348),
        (20.563, 0.099, None),  # 30
        (19.5078, 2.277, 1.92286),
        (25.9096, d32, None),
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

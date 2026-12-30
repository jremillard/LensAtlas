"""Miniature camera lens, 7 elements, 3.74 mm, f/1.74. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.1598, -0.002947, 0.059079, -0.25, 0.62731, -0.99866, 0.99127, -0.59416, 0.18909, -0.024187),
    2: (-31.7412, -0.051916, -0.079253, 0.32517, -0.67064, 0.99558, -1.075, 0.74648, -0.28833, 0.046252),
    4: (-21.0926, -0.096307, -0.022559, 0.16668, 0.27814, -0.95164, 0.6502, 0.48869, -0.82445, 0.29723),
    5: (1.3261, 0.00075238, -0.28121, 1.9946, -8.5449, 25.497, -49.03, 57.892, -38.216, 10.922),
    6: (99.0, 0.059919, -0.46251, 2.0732, -9.5739, 29.957, -59.051, 70.639, -46.79, 13.227),
    7: (99.0, -0.0010006, -0.55019, 2.2064, -7.6114, 17.336, -24.846, 21.435, -10.157, 2.0163),
    8: (-52.4279, -0.17164, -0.068875, -1.5239, 8.8392, -27.34, 51.518, -58.119, 35.575, -8.9622),
    9: (-99.0, -0.10826, -0.24999, 0.5531, -1.2089, 2.3812, -2.6946, 1.1908, 0.16468, -0.17714),
    10: (99.0, -0.10231, -0.10716, 0.4405, -1.0656, 2.1325, -2.8383, 2.1695, -0.86343, 0.13984),
    11: (-99.0, -0.11812, -0.084912, 0.33588, -0.73397, 1.242, -1.3608, 0.87432, -0.29832, 0.041691),
    12: (36.4459, 0.11117, -0.10299, 0.031637, -0.092358, 0.12846, -0.096552, 0.043389, -0.010669, 0.0010862),
    13: (-20.8404, 0.13597, 0.087825, -0.20684, 0.10616, -0.00099885, -0.019335, 0.0078772, -0.0013275, 8.4934e-05),
    14: (99.0, -0.11203, 0.043991, -0.0079466, 0.028601, -0.026171, 0.010111, -0.0020052, 0.00020337, -8.4222e-06),
    15: (-6.8175, -0.087772, 0.041321, -0.015802, 0.0049293, -0.0014134, 0.00034692, -5.8639e-05, 5.57e-06, -2.1932e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.5314, 0.6659, 1.55),  # 1
    (6.3934, 0.0726, None),
    (0.0, 0.03, None),
    (8.2295, 0.23, 1.67),
    (3.6668, 0.2092, None),  # 5
    (-100.0, 0.242, 1.54),
    (99.0, 0.0978, None),
    (8.5527, 0.18, 1.55),
    (-97.155, 0.2, None),
    (-55.2175, 0.2274, 1.67),  # 10
    (99.0, 0.4348, None),
    (10.9949, 0.456, 1.55),
    (-2.0348, 0.14, None),
    (99.0, 0.49, 1.54),
    (1.171, 0.2943, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.38, None),  # 17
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))

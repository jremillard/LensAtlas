"""Projection lens with an image inside, 25 elements, -11.17 mm, f/2.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 35
EPD = 0.56  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-114.9751, 0.0001367549, -6.436623e-07, -1.559885e-08, 1.018e-10, 2.649989e-12, -1.813482e-14, -7.222037e-17, 1.882934e-19, 5.303331e-22, -5.619013e-23, 1.144556e-24, 1.399817e-26, -1.42999e-28, 6.810748e-31, -1.122062e-32, 8.544183e-35, 0.0, 0.0),
    2: (1.9329, 0.0001861171, -5.405512e-07, -2.182088e-08, -1.781974e-10, 7.089035e-13, 1.001667e-14, 9.857217e-16, -3.616643e-18, 1.021554e-19, -2.945579e-21, -3.428363e-23, 1.665779e-25, 1.036005e-26, -5.887774e-29, -1.198372e-31, -2.068852e-34, 0.0, 0.0),
    25: (0.0, 0.0, 2.429166e-06, 0.0, -2.341389e-09, 0.0, -5.612907e-13, 0.0, 1.122402e-15, 0.0, -1.570154e-18, 0.0, 1.095334e-21, 0.0, -1.721408e-25, 0.0, -4.252996e-29, 0.0, 4.690821e-33),
    26: (0.0, 0.0, 4.492833e-06, 0.0, -2.777026e-09, 0.0, -2.525855e-13, 0.0, 1.226244e-16, 0.0, 7.684732e-21, 0.0, 1.240795e-22, 0.0, 2.482614e-26, 0.0, -4.008319e-29, 0.0, 6.223394e-33),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-152.761, 7.53, 1.50919),  # 1
    (153.34, 15.73, None),
    (107.614, 3.91, 1.83481),
    (42.974, 19.69, None),
    (170.226, 3.25, 1.83481),  # 5
    (40.134, 21.88, None),
    (-68.478, 2.85, 1.497),
    (128.472, 32.02, None),
    (341.55, 10.27, 1.883),
    (-115.972, 0.1, None),  # 10
    (138.435, 8.87, 1.883),
    (1453.52, 66.6, None),
    (102.41, 9.57, 1.618),
    (-64.511, 7.61, None),
    (-46.821, 2.0, 1.738),  # 15
    (157.917, 3.78, None),
    (-123.688, 2.04, 1.86966),
    (170.819, 3.13, None),
    (336.96, 14.98, 1.497),
    (-50.026, 4.24, None),  # 20
    (307.69, 12.87, 1.437),
    (-71.808, 0.99, None),
    (-193.124, 4.83, 1.437),
    (-99.852, 0.2, None),
    (2650.369, 7.51, 1.58699),  # 25
    (-123.204, 164.81, None),
    (0.0, 13.12, 1.83481),
    (-136.592, 38.64, None),
    (-174.72, 14.31, 1.738),
    (147.141, 9.24, None),  # 30
    (-480.954, 11.07, 1.83481),
    (-93.508, 62.52, None),
    (-115.734, 8.71, 1.437),
    (-75.896, 113.2, None),
    (0.0, 32.69, None),  # 35
    (-1532.789, 7.92, 1.48749),
    (-253.423, 1.0, None),
    (131.051, 16.29, 1.437),
    (-79.321, 4.06, None),
    (-70.652, 2.01, 1.738),  # 40
    (703.598, 7.0, None),
    (57.077, 11.82, 1.437),
    (-386.993, 0.83, None),
    (-276.142, 4.22, 1.738),
    (69.348, 13.49, None),  # 45
    (538.642, 10.53, 1.437),
    (-146.704, 3.91, None),
    (203.21, 15.09, 1.85451),
    (497.451, 5.01, None),
    (-1187.71, 15.41, 1.86966),  # 50
    (-115.497, 15.0, None),
    (0.0, 70.0, 1.5168),
    (0.0, 41.56, None),  # 53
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
out["f"] = focal_length(lens)
print(json.dumps(out))

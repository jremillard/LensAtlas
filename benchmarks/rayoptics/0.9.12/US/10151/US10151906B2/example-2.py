"""Projection lens with an image inside, 20 elements, 5.4828 mm, f/1.98. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 25
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-2.762574479, 0.002341641899, -2.168564169e-05, -1.158971105e-05, 9.492569075e-07, -3.651209106e-08, 6.283036594e-10, 1.091369086e-11, -1.127869672e-12, 3.991056837e-14, -8.362634774e-16, 1.054357893e-17, -7.129531196e-20, 1.77053902e-22, 1.275920991e-25),
    2: (-4.948303644, 0.001857823304, -4.042122645e-05, 2.340227731e-05, -3.731605849e-06, 2.377828953e-07, -6.778995393e-09, 6.208627231e-11, -1.191185689e-12, 1.548338887e-13, -4.781380761e-15, 1.226781586e-17, 1.900595378e-18, -3.549780231e-20, 2.032349459e-22),
    5: (0.0, 0.0, -1.892017932e-05, 0.0, 1.070373098e-08, 0.0, 1.192117171e-11, 0.0, 1.61560865e-15, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    19: (-29.11079643, 0.0002618244629, -1.79770459e-05, -1.211955387e-05, 7.854495304e-06, -2.615535228e-06, 2.627605878e-07, 1.343656221e-08, -4.425421214e-09, 2.065535536e-10, 8.470030072e-12, 9.069428403e-14, -1.435607631e-13, 9.152103329e-15, -1.756585341e-16),
    20: (5.117107563, -0.0003038708695, 0.0002002397248, 6.917182193e-07, -1.191935543e-05, 1.857309005e-06, -9.713763453e-08, -2.737894216e-09, 3.131968489e-10, 1.703990736e-11, -1.14583604e-12, 5.02395968e-14, -1.945326094e-14, 1.632151335e-15, -3.985061467e-17),
    21: (0.0, 0.0, -1.796231891e-06, 0.0, -3.051151602e-09, 0.0, 1.342699602e-12, 0.0, 4.605173808e-16, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-6.3844, 3.601, 1.53158),  # 1
    (-9.9632, 7.4994, None),
    (85.5421, 2.5005, 1.713),
    (20.1143, 6.3608, None),
    (35.5193, 1.8003, 1.6968),  # 5
    (15.0057, 11.3123, None),
    (-22.9407, 1.3991, 1.59282),
    (-58.2228, 2.4595, None),
    (-67.3107, 5.7464, 1.83481),
    (-30.6699, 2.4998, None),  # 10
    (58.6685, 2.6358, 1.90366),
    (147.1726, 26.1562, None),
    (93.0136, 6.393, 1.497),
    (-31.028, 0.2002, None),
    (25.8974, 11.1765, 1.59282),  # 15
    (-28.169, 1.3498, 1.80518),
    (28.169, 9.6111, 1.497),
    (-42.0166, 5.0498, None),
    (33.4464, 6.001, 1.491),
    (47.1844, 33.8319, None),  # 20
    (-219.0017, 9.0213, 1.834),
    (-32.5684, 32.0065, None),
    (-63.658, 7.7646, 1.83481),
    (-28.1802, 2.1006, 1.84666),
    (-41.8317, 35.7964, None),  # 25
    (-34.7977, 1.499, 1.89286),
    (55.9464, 0.8278, None),
    (108.9972, 4.5019, 1.90366),
    (-47.2956, 3.1914, None),
    (-19.8064, 1.0038, 1.69895),  # 30
    (78.8491, 8.8829, 1.59282),
    (-30.5391, 0.1997, None),
    (265.3196, 9.9574, 1.497),
    (-37.5094, 0.2003, None),
    (91.2554, 5.8881, 1.89286),  # 35
    (-190.3385, 18.4453, None),
    (0.0, 73.0, 1.51633),
    (0.0, 0.0001572073, None),  # 38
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

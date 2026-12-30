"""Wide projection lens with intermediate picture. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 38
EPD = 0.39  # no value depends on it

POSITIONS = {  # d35, d37, d46, d50
    1: (61.78, 24.05, 24.57, 1.8448),
    2: (56.47, 25.72, 28.21, 1.8448),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-0.87759492, -0.0002412838, 0.00011576083, -4.7837274e-06, -1.4885746e-08, 5.9338659e-09, -1.0813549e-10, -2.6527974e-12, 1.0686855e-13, -1.6079198e-17, -4.4261025e-17, 4.275045e-19, 8.6361292e-21, -1.5699496e-22, -5.135409e-25, 2.4048697e-26, -6.6797998e-29, -1.4000061e-30, 8.3592312e-33),
    2: (0.0018467, -1.2198494e-05, 5.3291799e-05, 5.7925131e-07, -1.7824154e-07, 2.1410757e-09, 2.2932249e-10, -4.8531282e-12, -1.7798846e-13, 5.411772e-15, 6.7191493e-17, -3.1829826e-18, -6.8375975e-21, 1.0586203e-21, -3.8253786e-24, -1.8372287e-25, 1.3001778e-27, 1.3176607e-29, -1.236732e-31),
}  # fmt: skip


def rows(d35, d37, d46, d50):
    """Surfaces 1 to 50: radius, thickness, index."""
    return [
        (-28.7363, 4.7831, 1.53158),  # 1
        (-61.3952, 6.0015, None),
        (76.6756, 2.3008, 1.804),
        (38.2745, 18.3639, None),
        (318.4499, 2.0001, 1.62299),  # 5
        (28.2362, 8.7638, None),
        (51.6778, 8.5085, 1.64769),
        (-12309.8934, 0.4654, None),
        (INF, 45.0, 1.5168),
        (INF, 1.3724, None),  # 10
        (-102.9471, 6.1165, 1.804),
        (-30.4895, 1.4315, None),
        (-25.9713, 1.2998, 1.80518),
        (-1757.4901, 3.1666, None),
        (-66.6462, 7.1076, 1.804),  # 15
        (-35.35, 0.1993, None),
        (115.732, 16.5255, 1.497),
        (-51.6615, 0.2, None),
        (119.0389, 19.934, 1.43875),
        (-47.0312, 1.7998, 1.84666),  # 20
        (-264.9301, 20.5999, None),
        (-127.6973, 7.7009, 1.83481),
        (-119.1408, 20.5999, None),
        (100.9714, 18.5738, 1.84666),
        (-528.0856, 0.2005, None),  # 25
        (46.8342, 16.4137, 1.80518),
        (81.8036, 17.2384, None),
        (-257.3541, 2.0007, 1.80518),
        (68.9517, 10.7754, None),
        (-113.8172, 2.0, 1.80518),  # 30
        (90.1106, 41.8599, None),
        (-533.8282, 17.7386, 1.804),
        (-70.1595, 79.9999, None),
        (75.3152, 1.9999, 1.80518),
        (59.4587, d35, None),  # 35
        (72.1212, 7.1528, 1.80518),
        (825.3841, d37, None),
        (INF, 23.8733, None),
        (-73.5725, 1.2, 1.84666),
        (66.3808, 0.1994, None),  # 40
        (54.9006, 10.064, 1.497),
        (-47.5628, 0.2, None),
        (79.1072, 15.1202, 1.497),
        (-35.7982, 0.101, None),
        (-35.4029, 1.2005, 1.8061),  # 45
        (-239.6832, d46, None),
        (90.4706, 6.3202, 1.92286),
        (-374.1162, 18.5, None),
        (INF, 42.8, 1.5168),
        (INF, d50, None),  # 50
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12684097B2/example-12")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["image_2"] = focus(lens)
print(json.dumps(out))

"""Zoom lens, 31 elements, 1 to 18.5 mm, f/1.54 to 1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 37
EPD = 0.05  # no value depends on it

POSITIONS = {  # d17, d26, d36, d56
    1: (0.79, 20.88, 0.3, 1.386389),
    2: (11.07, 8.7, 2.2, 1.38863),
    3: (15.67, 0.61, 5.69, 1.392281),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    28: (0.0, 8.279e-05, 5.365e-06, -3.692e-07, 1.091e-08),
}  # fmt: skip


def rows(d17, d26, d36, d56):
    """Surfaces 1 to 56: radius, thickness, index."""
    return [
        (45.9243, 0.6528, 1.77621),  # 1
        (14.0645, 5.048, None),
        (-25.4381, 0.625, 1.77621),
        (2688.8567, 0.0208, None),
        (34.228, 1.2885, 1.72311),  # 5
        (96.0192, 1.2292, None),
        (-183.535, 2.1223, 1.49845),
        (-21.9311, 0.0278, None),
        (-226.7499, 0.6111, 1.81265),
        (37.5326, 1.886, 1.49845),  # 10
        (-56.6509, 5.0113, None),
        (82.3692, 2.3719, 1.49845),
        (-25.2551, 0.0208, None),
        (28.2477, 1.7269, 1.49845),
        (-596.933, 0.0208, None),  # 15
        (16.367, 1.1995, 1.62286),
        (24.732, d17, None),
        (12.1265, 0.2083, 1.88815),
        (6.5623, 0.8078, None),
        (-33.3281, 0.2083, 1.77621),  # 20
        (16.5485, 0.8908, None),
        (-7.1723, 0.2083, 1.77621),
        (-84.4939, 1.1282, 1.81643),
        (-5.4494, 0.0938, None),
        (-5.118, 0.2083, 1.82017),  # 25
        (-34.9377, d26, None),
        (-105.2966, 0.7315, 1.62287),
        (-13.5994, 0.0278, None),
        (54.7497, 0.3472, 1.65223),
        (8.3181, 1.7793, 1.59143),  # 30
        (-21.611, 0.0278, None),
        (26.2645, 1.2422, 1.60548),
        (-13.8744, 0.3482, 1.85501),
        (-36.3407, 0.0278, None),
        (18.6093, 1.0804, 1.62032),  # 35
        (-21.5963, d36, None),
        (INF, 0.4442, None),
        (-7.927, 0.2083, 1.73234),
        (4.8729, 0.5829, 1.85504),
        (9.8342, 0.8534, None),  # 40
        (-4.6154, 0.25, 1.75844),
        (17.2111, 1.2241, 1.73429),
        (-4.8554, 3.125, None),
        (-24.5683, 0.25, 1.75844),
        (4.3724, 1.4629, 1.55098),  # 45
        (-6.0628, 0.0278, None),
        (17.1779, 0.25, 1.83932),
        (4.2602, 1.106, 1.48915),
        (-22.5184, 0.0278, None),
        (17.9182, 1.1574, 1.49845),  # 50
        (-4.5914, 0.25, 1.81264),
        (-20.932, 0.0694, None),
        (12.4418, 1.1936, 1.48915),
        (-5.1665, 0.6944, None),
        (INF, 6.9444, 1.51825),  # 55
        (INF, d56, None),  # 56
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6282032B1/embodiment-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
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

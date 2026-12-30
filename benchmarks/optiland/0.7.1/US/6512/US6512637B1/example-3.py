"""Zoom lens, 26 elements, 5 to 50 mm, f/1.84 to 2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 30
EPD = 0.25  # no value depends on it

POSITIONS = {  # d17, d26, d29, d49
    1: (0.52, 32.93, 9.0, 8.365448),
    2: (25.97, 5.72, 10.76, 8.368168),
    3: (36.66, 4.38, 1.41, 8.348642),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 8.013e-07, -1.005e-10, -1.302e-15, -8.78e-18),
}  # fmt: skip


def rows(d17, d26, d29, d49):
    """Surfaces 1 to 49: radius, thickness, index."""
    return [
        (213.485, 2.3, 1.77621),  # 1
        (32.596, 22.45, None),
        (-92.715, 1.9, 1.77621),
        (149.675, 3.33, None),
        (80.432, 5.69, 1.81264),  # 5
        (253.546, 1.63, None),
        (291.54, 9.56, 1.62286),
        (-75.54, 6.2, None),
        (101.805, 9.09, 1.4572),
        (-94.777, 1.18, None),  # 10
        (-83.573, 2.0, 1.80642),
        (48.306, 13.15, 1.49845),
        (-84.619, 0.2, None),
        (99.95, 8.33, 1.62033),
        (-112.886, 0.2, None),  # 15
        (46.834, 5.55, 1.73234),
        (119.468, d17, None),
        (44.508, 0.8, 1.88815),
        (14.003, 3.29, None),
        (74.61, 0.8, 1.83945),  # 20
        (18.213, 4.09, None),
        (-26.639, 4.39, 1.81264),
        (-10.631, 0.8, 1.88815),
        (-57.454, 0.2, None),
        (44.409, 3.46, 1.57829),  # 25
        (-41.153, d26, None),
        (-23.937, 0.8, 1.77621),
        (57.157, 2.8, 1.85496),
        (-116.746, d29, None),
        (INF, 1.4, None),  # 30
        (189.661, 3.65, 1.64419),
        (-51.644, 0.2, None),
        (181.249, 3.2, 1.48915),
        (-93.616, 0.2, None),
        (99.207, 5.85, 1.51976),  # 35
        (-30.083, 1.3, 1.88845),
        (-237.177, 31.1, None),
        (108.969, 5.71, 1.48915),
        (-39.063, 0.2, None),
        (-180.195, 1.4, 1.81078),  # 40
        (29.19, 6.14, 1.48915),
        (-207.934, 0.2, None),
        (66.112, 8.99, 1.48915),
        (-23.338, 1.5, 1.88815),
        (-81.042, 0.2, None),  # 45
        (63.594, 6.32, 1.48915),
        (-46.878, 5.0, None),
        (INF, 50.0, 1.51825),
        (INF, d49, None),  # 49
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6512637B1/example-3")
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

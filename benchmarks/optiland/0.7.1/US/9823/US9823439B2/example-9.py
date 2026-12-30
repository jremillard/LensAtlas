"""Miniature camera lens, 5 elements, 4.03 mm, f/2.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-1.221, 0.04285, 0.03676, -0.08529, 0.08817, -0.04213, -0.02306, 0.0),
    3: (0.0, -0.2288, 0.07823, 0.6788, -1.461, 1.188, -0.3894, 0.01377),
    4: (0.0, -0.2664, 0.3906, 0.3689, -1.301, 1.169, -0.2729, -0.07337),
    5: (-11.14, -0.04846, 0.4099, -0.8519, 2.844, -5.992, 6.434, -2.616),
    6: (0.0, -0.2365, 0.1547, -1.07, 3.659, -6.371, 5.532, -1.79),
    7: (0.0, -0.1999, 0.083, -0.507, 1.354, -1.789, 1.201, -0.3049),
    8: (99.0, 0.1309, -0.1855, 0.07032, 0.006241, -0.02256, 0.008945, -0.001048),
    9: (-7.086, 0.3258, -0.3346, 0.1834, -0.06511, 0.01433, -0.001731, 8.623e-05),
    10: (0.0, -0.07647, -0.04924, 0.04319, -0.01258, 0.001806, -0.0001275, 3.445e-06),
    11: (-6.504, -0.08871, 0.03026, -0.009753, 0.002056, -0.0002336, 1.156e-05, -1.005e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.309, None),  # 1
    (1.454, 0.599, 1.5438),
    (6.011, 0.052, None),
    (11.135, 0.235, 1.6503),
    (3.984, 0.413, None),  # 5
    (-28.836, 0.31, 1.5348),
    (-18.091, 0.557, None),
    (45.466, 0.659, 1.5438),
    (-2.257, 0.081, None),
    (6.204, 0.58, 1.5348),  # 10
    (1.184, 0.5, None),
    (INF, 0.21, 1.5168),
    (INF, 0.465, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9823439B2/example-9")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))

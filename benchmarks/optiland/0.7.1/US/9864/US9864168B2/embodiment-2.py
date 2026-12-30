"""Near-infrared lens, 3 elements, 2.5631 mm, f/2.19. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.0, -0.054, 0.0294, -0.662, 1.39, -10.1, 37.6, -57.8),
    3: (0.0, -0.205, -0.869, 1.55, -3.56, 1.05, 0.0, 0.0),
    4: (0.0, -0.257, -1.43, 10.1, -29.7, 47.0, -35.3, 0.0),
    5: (2.402905, -0.152, 1.41, -2.79, 6.42, -5.4, 2.34, 0.0),
    6: (-0.62102, -0.982, 0.959, -0.671, 0.246, -0.00659, -0.0121, 0.0),
    7: (-4.03413, -0.511, 0.591, -0.508, 0.271, -0.0823, 0.0105, 0.000179),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.1275, None),  # 1
    (1.190429, 0.51, 1.6175),
    (11.50411, 0.25357, None),
    (-1.25471, 0.524634, 1.6175),
    (-1.50217, 0.572298, None),  # 5
    (1.274121, 0.35, 1.6175),
    (0.859237, 0.36, None),
    (INF, 0.21, 1.5115),
    (INF, 0.3, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9864168B2/embodiment-2")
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

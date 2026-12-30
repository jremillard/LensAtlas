"""Miniature camera lens, 3 elements, 2.93 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.3579, 0.1225, -0.19158, -0.47555, 4.481, -14.445, 0.0),
    3: (-4.8415, -0.19973, -0.12521, -1.7803, -0.20968, -0.5355, 0.0),
    4: (-0.83277, -0.38912, 0.40893, 1.6316, -16.319, 4.0529, 45.102),
    5: (4.0593, -0.25022, 0.9465, -0.35211, -1.2611, 2.3783, -0.9784),
    6: (-4.738, -0.35614, 0.28194, -0.093091, -0.012499, 0.0098036, -0.00026804),
    7: (-4.2132, -0.27876, 0.19792, -0.089753, 0.017685, -0.0004718, -0.00045338),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.105, None),  # 1
    (1.092, 0.433, 1.566),
    (14.454, 0.34, None),
    (-1.172, 0.591, 1.634),
    (-2.57, 0.483, None),  # 5
    (1.083, 0.489, 1.544),
    (0.999, 0.5, None),
    (INF, 0.2, 1.517),
    (INF, 0.412, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8797658B2/embodiment-5")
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

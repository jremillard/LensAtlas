"""Infrared projection lens, 3 elements, 4.8 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-0.28762, 0.013589, 0.12126, -0.73627, 2.8705, -5.9017, 6.3347, -2.7556),
    4: (-146.22, 0.16193, -0.19416, 0.23439, 0.35854, -2.6531, 4.3969, -2.784),
    5: (-28.281, -2.7394, 38.785, -674.99, 8299.3, -64278.0, 272380.0, -475000.0),
    6: (2.7667, 1.1642, -4.2362, -267.73, 8732.3, -137100.0, 1015500.0, -2930000.0),
    7: (-170.85, -1.5475, 14.958, -144.28, 897.14, -3425.9, 7188.6, -6151.7),
    8: (-1.6623, -0.55562, 2.1309, -12.893, 38.135, -60.214, 39.8, -2.0552),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.479, None),  # 1
    (INF, -0.479, None),
    (0.921, 0.74, 1.6125),
    (6.376, 0.61, None),
    (-0.99, 0.25, 1.6125),  # 5
    (0.73, 0.606, None),
    (-2.318, 0.754, 1.6125),
    (-0.792, 0.544, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11009679B2/embodiment-4")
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

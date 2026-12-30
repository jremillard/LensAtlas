"""Infrared lens, 4 elements, 2.974 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-6.6492, 0.156, -0.17992, 0.1114, -0.19274, 0.21906, -0.24314),
    4: (-171.48, -0.035026, -0.15183, 0.11305, -0.467, 0.62123, -0.30899),
    5: (1.5854, -0.042226, -0.71548, 0.94217, -0.28779, 0.92263, -0.88819),
    6: (-0.64621, 0.63031, -1.8388, 2.1181, -1.339, 0.90509, -0.34831),
    7: (-14.071, 0.66874, -1.531, 1.8625, -1.9727, 1.4327, -0.43275),
    8: (-21.856, -0.15342, 0.2832, -0.32555, 0.084369, 0.056751, -0.025133),
    9: (-0.94836, -0.3644, 0.19139, -0.10481, 0.041103, -0.008529, 0.000687),
    10: (-0.79939, -0.32013, 0.12206, -0.042182, 0.008678, -0.000849, 1.1e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.121, None),  # 1
    (INF, -0.121, None),
    (1.692, 0.484, 1.6235),
    (8.008, 0.546, None),
    (-2.045, 0.319, 1.6235),  # 5
    (-2.148, 0.194, None),
    (-1.172, 0.505, 1.6235),
    (-1.718, 0.122, None),
    (0.954, 0.567, 1.6235),
    (1.014, 0.744, None),  # 10
    (INF, 0.3, 1.517),
    (INF, 0.365, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10209495B2/embodiment-2")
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

"""Dot projector lens, 4 lenses, 4.25 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.8272, 0.36323, -0.96699, 0.19994, 2.8178, -7.4025, 0.0, 0.0),
    2: (0.0, 0.44282, -0.1381, -4.5518, 28.758, -120.61, 214.59, -124.13),
    3: (0.0, 0.33197, -9.9161, 105.97, -1764.7, 18742.0, -111570.0, 284530.0),
    4: (-25.6724, 3.0244, -19.525, 217.02, -2732.7, 25851.0, -138540.0, 312370.0),
    5: (-60.0006, -0.92369, 7.0146, -35.276, 128.28, -291.4, 362.66, -174.35),
    6: (3.8775, -0.36876, -0.00752, 23.023, -142.95, 431.83, -662.76, 414.16),
    7: (3.22, -0.33232, -0.14068, 12.417, -72.617, 202.87, -286.2, 160.07),
    8: (-0.2111, -0.04656, -0.03661, -0.01103, 0.66582, -3.3885, 6.1323, -4.2951),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.0328, 0.5651, 1.6337),  # 1
    (-50.1267, 0.6226, None),
    (-1.0832, 0.28, 1.74),
    (1.2237, 0.5676, None),
    (-1.9027, 0.2983, 1.526),  # 5
    (-1.7319, 0.05, None),
    (-2.1769, 0.4464, 1.81),
    (-1.0282, -0.2625, None),
    (INF, 0.0, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10969565B2/example-9")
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

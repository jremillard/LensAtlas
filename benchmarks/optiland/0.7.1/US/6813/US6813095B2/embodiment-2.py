"""Two-lens phone camera lens. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.38759, 0.02922, 0.02354, -0.035834, 0.032315),
    2: (2.842662, 0.11403, -0.5272025, 2.8131, -6.9866),
    4: (0.0, -0.119044, 0.239381, -0.327872, 1.20281),
    5: (-2.640205, -0.275025, 0.0729738, -0.0355038, -0.0260056),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.54589, 0.75, 1.583),  # 1
    (1.09497, 0.307272, None),
    (INF, 0.16629, None),
    (-2.38316, 1.375, 1.51633),
    (-0.99183, 2.396941, None),  # 5
    (INF, 0.625, 1.5168),
    (INF, 0.625, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6813095B2/embodiment-2")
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

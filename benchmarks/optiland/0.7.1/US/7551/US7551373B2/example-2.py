"""Small wide-angle lens, 4 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.15839176, -0.029458494, 0.012399661, -0.0045136915),
    4: (0.0, 0.085044469, 0.7590092, -0.99410758, 0.82857573),
    8: (0.0, -0.18103517, 0.01886528, 0.20580995, -0.28019987),
    9: (0.0, 0.10839222, -0.22289569, 0.26052088, -0.082524062),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (18.64395, 0.51884, 1.72916),  # 1
    (2.39118, 1.60459, None),
    (-4.56561, 0.51884, 1.53048),
    (4.04117, 0.89532, None),
    (-10.76378, 0.92015, 1.7859),  # 5
    (-1.72484, 0.43796, None),
    (INF, 0.94098, None),
    (-4.88805, 0.97305, 1.53048),
    (-1.19585, 0.74917, None),
    (INF, 0.79123, 1.546),  # 10
    (INF, 0.19456, 1.5255),
    (INF, 0.5381661, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7551373B2/example-2")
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

"""Scanner reading lens, 6 elements, 43 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.640355, 2.04058e-06, -1.10226e-08, -9.86561e-11, 1.31621e-12),
    7: (-0.014549, 5.67421e-06, -2.1419e-08, 7.4118e-10, -2.73448e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.472, 6.917, 1.816),  # 1
    (138.738, 2.257, 1.80306),
    (38.432, 0.1, None),
    (15.562, 2.784, 1.847),
    (10.784, 9.827, None),  # 5
    (-9.904, 2.149, 1.847),
    (-13.391, 0.1, None),
    (-99.262, 2.177, 1.80758),
    (90.038, 5.414, 1.82866),
    (-20.73, 27.95, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.102072, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-66")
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

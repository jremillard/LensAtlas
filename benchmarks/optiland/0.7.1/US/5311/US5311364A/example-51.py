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
    3: (0.041769, 1.43347e-07, 1.00566e-09, 2.56045e-11, 3.04923e-13),
    4: (-0.005284, -7.20731e-07, 3.30973e-09, 1.14995e-10, 2.56502e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.063, 7.098, 1.816),  # 1
    (115.497, 2.223, 1.84316),
    (34.754, 0.475, None),
    (13.579, 2.336, 1.847),
    (10.023, 10.311, None),  # 5
    (-8.488, 1.878, 1.83824),
    (-10.765, 0.438, None),
    (-86.003, 2.182, 1.84068),
    (131.107, 5.532, 1.8169),
    (-20.536, 27.045, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.172088, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-51")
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

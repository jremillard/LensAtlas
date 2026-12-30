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
    3: (0.049941, 1.90123e-07, -1.80318e-09, -8.85395e-12, 2.18204e-13),
    7: (-0.003627, 2.08008e-06, -7.45899e-09, 9.03218e-11, 2.23502e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.1, 7.078, 1.816),  # 1
    (106.567, 2.221, 1.84666),
    (34.975, 0.391, None),
    (13.42, 2.333, 1.84666),
    (9.961, 10.25, None),  # 5
    (-8.701, 1.913, 1.84666),
    (-11.126, 0.415, None),
    (-86.69, 2.268, 1.84666),
    (175.664, 5.62, 1.816),
    (-20.471, 27.099, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.164475, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-64")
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

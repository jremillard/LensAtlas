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
    4: (-0.036686, -2.88158e-06, -8.07566e-09, 3.97835e-11, -1.95659e-12),
    7: (-0.004991, 5.49047e-06, -4.71493e-08, 1.0196e-09, -3.91207e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.642, 6.636, 1.816),  # 1
    (113.553, 2.288, 1.84666),
    (41.837, 0.1, None),
    (16.243, 3.05, 1.84666),
    (11.011, 10.368, None),  # 5
    (-9.843, 2.58, 1.84666),
    (-13.354, 0.1, None),
    (-116.491, 1.691, 1.84666),
    (158.692, 4.77, 1.816),
    (-20.934, 27.787, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.113692, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-58")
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

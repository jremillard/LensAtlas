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
    4: (-0.041853, -2.67591e-06, 6.54582e-09, -4.53012e-10, -7.96081e-12),
    5: (0.025492, 5.60604e-06, 5.41652e-08, -2.96158e-11, -1.32509e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.046, 7.551, 1.816),  # 1
    (93.121, 2.979, 1.84666),
    (39.678, 0.166, None),
    (17.394, 2.626, 1.84666),
    (11.326, 9.936, None),  # 5
    (-8.628, 2.021, 1.84666),
    (-11.045, 0.1, None),
    (-106.856, 2.264, 1.84666),
    (124.633, 5.395, 1.816),
    (-20.757, 26.667, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.131994, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-76")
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

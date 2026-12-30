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
    4: (-0.016945, -1.39906e-06, -1.87671e-08, 2.77907e-10, -2.70287e-12),
    7: (0.000458, 6.70937e-06, -7.10084e-08, 1.23191e-09, -6.02898e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (18.178, 4.803, 1.72916),  # 1
    (109.538, 1.272, 1.78472),
    (45.59, 0.1, None),
    (15.334, 3.85, 1.84666),
    (10.363, 10.239, None),  # 5
    (-10.178, 3.186, 1.74077),
    (-14.274, 0.1, None),
    (-176.476, 1.0, 1.68893),
    (77.144, 5.171, 1.72916),
    (-22.216, 27.846, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.109601, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-59")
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

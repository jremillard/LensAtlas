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
    3: (0.063843, 2.43121e-07, -2.31338e-09, -1.33121e-11, 2.43194e-13),
    10: (-0.008317, 3.77233e-07, -9.4607e-10, -2.05265e-12, -3.37376e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.082, 7.041, 1.816),  # 1
    (114.666, 2.157, 1.84312),
    (34.722, 0.396, None),
    (13.444, 2.326, 1.847),
    (9.973, 10.264, None),  # 5
    (-8.678, 1.883, 1.84433),
    (-11.083, 0.387, None),
    (-87.129, 2.206, 1.83899),
    (131.837, 5.55, 1.81808),
    (-20.55, 27.341, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.168087, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-54")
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

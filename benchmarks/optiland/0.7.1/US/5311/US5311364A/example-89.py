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
    6: (0.023181, -2.26235e-05, 1.21559e-08, -4.49105e-09, 5.09494e-11),
    10: (0.001269, 8.51319e-09, -3.0463e-09, 8.54878e-11, 1.48194e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.064, 5.988, 1.72916),  # 1
    (117.16, 2.101, 1.78472),
    (43.094, 0.1, None),
    (13.184, 3.094, 1.84666),
    (9.515, 10.304, None),  # 5
    (-10.558, 3.314, 1.74077),
    (-15.515, 0.1, None),
    (-104.164, 1.0, 1.68893),
    (86.842, 5.998, 1.72916),
    (-19.111, 28.037, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.109091, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-89")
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

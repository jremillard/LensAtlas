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
    1: (-0.029247, -1.17034e-06, 2.88618e-10, -2.06262e-11, 1.4384e-15),
    7: (-0.015128, 6.1667e-06, -5.49297e-08, 1.30015e-09, -5.67732e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.36, 5.651, 1.81079),  # 1
    (157.986, 1.739, 1.76552),
    (40.478, 0.1, None),
    (16.379, 3.293, 1.83683),
    (10.905, 10.733, None),  # 5
    (-10.208, 2.352, 1.83683),
    (-14.045, 0.1, None),
    (-89.681, 1.0, 1.80774),
    (96.139, 4.999, 1.82891),
    (-20.317, 28.779, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.076605, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-39")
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

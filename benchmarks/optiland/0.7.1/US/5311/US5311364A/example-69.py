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
    3: (0.60636, 1.567e-06, -8.87205e-09, -7.15108e-11, 1.0318e-12),
    8: (9.710604, -1.3376e-06, 6.51084e-09, -5.34907e-12, 1.9158e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (18.552, 6.508, 1.72916),  # 1
    (97.28, 2.718, 1.78472),
    (40.372, 0.1, None),
    (14.149, 2.905, 1.84666),
    (10.096, 10.033, None),  # 5
    (-8.902, 2.661, 1.74077),
    (-12.03, 0.1, None),
    (-120.239, 1.0, 1.68893),
    (68.426, 5.667, 1.72916),
    (-20.378, 28.265, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 0.005135015, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-69")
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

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
    10: (-0.039463, 1.67673e-06, -4.57731e-09, 2.3675e-11, 1.49544e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (18.647, 5.904, 1.72916),  # 1
    (100.194, 2.084, 1.78472),
    (39.54, 0.1, None),
    (13.765, 3.072, 1.84666),
    (10.002, 10.445, None),  # 5
    (-8.865, 2.617, 1.74077),
    (-12.044, 0.1, None),
    (-110.436, 1.0, 1.68893),
    (71.375, 5.638, 1.72916),
    (-20.108, 27.998, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.140024, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-23")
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

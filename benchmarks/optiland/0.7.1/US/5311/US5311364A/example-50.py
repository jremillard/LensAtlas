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
    3: (0.429091, 9.59661e-07, 1.46103e-08, 2.54603e-10, -7.61938e-13),
    4: (-0.052498, -4.48434e-06, 2.4733e-08, 1.81893e-10, 5.49511e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (18.447, 6.706, 1.72916),  # 1
    (88.776, 3.119, 1.78472),
    (44.44, 0.1, None),
    (16.766, 3.346, 1.84666),
    (10.932, 9.754, None),  # 5
    (-8.587, 2.57, 1.74077),
    (-11.378, 0.1, None),
    (-139.506, 1.0, 1.68893),
    (61.711, 5.498, 1.72916),
    (-20.729, 26.349, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.128593, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-50")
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

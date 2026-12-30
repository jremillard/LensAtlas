"""Camera lens, 6 elements, 6 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.42107, 0.00056774, 0.00015518, -5.0419e-06, -1.5842e-07, 1.0388e-07),
    7: (-2.3348, 0.0015768, 7.9947e-05, -3.3498e-05, 5.2856e-06, -2.4338e-07),
    9: (-8.0636, 0.0033642, 8.706e-05, 7.3358e-07, -2.8962e-07, 2.4122e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (9.483, 1.17, 1.492),  # 1
    (3.221, 3.5, None),
    (INF, 1.0, 1.492),
    (INF, 3.6, None),
    (9.595, 1.5, 1.72916),  # 5
    (-14.787, 1.0, None),
    (8.889, 3.0, 1.492),
    (-3.478, 1.2, 1.583),
    (108.53, 1.0, None),
    (INF, 2.8, 1.51633),  # 10
    (INF, 3.228194, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5774279A/example-2")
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

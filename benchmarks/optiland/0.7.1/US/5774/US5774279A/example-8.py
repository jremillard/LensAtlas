"""Camera lens, 4 elements, 3.2 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.357083, -0.0024232, 0.00110836, -0.000190613, 1.22244e-05),
    8: (-12.0921, -0.0021604, -0.00026399, -8.87188e-06, 4.5663e-06),
    10: (-8730320.0, -0.00393597, -0.000237686, 3.05305e-05, -1.60686e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (7.534, 1.0, 1.492),  # 1
    (2.328, 5.0, None),
    (INF, 2.0, 1.514),
    (INF, 1.0, 1.492),
    (INF, 4.6, None),  # 5
    (5.907, 1.6, 1.48749),
    (-5.907, 0.5, None),
    (12.079, 2.5, 1.492),
    (-2.534, 1.0, 1.583),
    (-492.074, 1.0, None),  # 10
    (INF, 0.8, 1.51633),
    (INF, 3.31166, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5774279A/example-8")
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

"""Camera lens, 6 elements, 4.4 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.3836, 0.0001108, 0.00016083, -1.4029e-05, 8.1696e-07, -1.1399e-08),
    9: (-2.2946, 0.001957, 0.00023176, -6.8738e-05, 1.0383e-05, -5.1624e-07),
    11: (-8.0647, 0.003085, 0.00027271, -1.2997e-05, -1.2639e-06, 3.93e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (15.38, 1.2, 1.492),  # 1
    (4.91, 1.8, None),
    (17.99, 1.2, 1.492),
    (5.629, 5.84, None),
    (INF, 1.0, 1.492),  # 5
    (INF, 3.6, None),
    (7.085, 1.5, 1.48749),
    (-12.843, 0.5, None),
    (5.536, 3.2, 1.492),
    (-3.5, 1.2, 1.583),  # 10
    (-112.655, 0.5, None),
    (-10.056, 1.2, 1.583),
    (169.353, 1.0, None),
    (INF, 2.8, 1.51633),
    (INF, 1.956056, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5774279A/example-6")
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

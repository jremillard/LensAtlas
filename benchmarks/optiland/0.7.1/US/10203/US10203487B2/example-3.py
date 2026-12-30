"""Wide-angle lens, 8 elements, 1.69 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.085  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.0, -2.0231e-05, 0.00015191, -8.0932e-07),
    10: (-0.7927, 0.00072589, 5.2675e-05, 0.0),
    15: (-9.044, 0.00029563, -1.24e-05, 0.0),
    16: (-0.4264, 0.0019975, -1.7495e-05, 1.7823e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (14.612, 1.0, 1.816),  # 1
    (6.588, 2.634, None),
    (13.352, 0.9, 1.816),
    (4.33, 2.519, None),
    (337.762, 0.8, 1.83481),  # 5
    (5.571, 1.821, None),
    (27.505, 2.0, 1.92286),
    (-8.81, 2.226, None),
    (-9.957, 1.604, 1.55332),
    (-4.809, 1.131, None),  # 10
    (INF, 1.581, None),
    (-9.179, 0.7, 1.92286),
    (6.161, 2.084, 1.618),
    (-10.068, 0.2, None),
    (7.493, 3.8, 1.55332),  # 15
    (-3.937, 1.0, None),
    (INF, 1.8, 1.51633),
    (INF, 3.0, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10203487B2/example-3")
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

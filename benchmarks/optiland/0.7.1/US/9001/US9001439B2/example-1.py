"""Wide-angle lens, 4 elements, 3.13 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -0.0003528, 2.507e-06, -3.053e-08, -1.32e-09, 0.0),
    2: (0.0, 0.005781, -9.955e-05, 1.217e-05, 8.349e-06, 1.168e-09),
    3: (0.0, 0.0007208, -0.0006424, 0.0, 0.0, 0.0),
    4: (0.0, 0.009683, 0.008629, 0.0, 0.0, 0.0),
    5: (0.0, 0.01927, 0.01505, 0.0, 0.0, 0.0),
    6: (-42.26, 0.0186, 0.005481, 0.0, 0.0, 0.0),
    8: (0.0, -0.008159, 0.006618, 0.0, 0.0, 0.0),
    9: (0.0, -0.02319, 0.01532, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (77.022, 0.9, 1.544),  # 1
    (36.316, 2.15, None),
    (-13.337, 1.0, 1.544),
    (-7.152, 0.09, None),
    (14.685, 1.0, 1.636),  # 5
    (-37.79, 0.35, None),
    (INF, 0.5, None),
    (3.751, 0.85, 1.544),
    (-4.549, 2.48, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9001439B2/example-1")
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

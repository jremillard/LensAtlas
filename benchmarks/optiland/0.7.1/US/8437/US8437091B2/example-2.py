"""Wide-angle lens, 3 elements, 0.5 mm, f/5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.025  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-8.15433, -0.733094, 0.783379, 0.0494383, -0.314264),
    2: (-1.36827, 10.1951, 13.6366, -666.103, 3069.23),
    3: (-0.54919, 3.7659, -30.9376, 782.579, -7112.08),
    4: (-1.0, 1.91646, 487.924, -60537.4, 1933940.0),
    6: (-0.00118851, -0.67218, -17.2455, 214.62, -730.63),
    7: (-5.49285, -5.61596, 44.7699, -220.98, 420.899),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.82342, 0.3, 1.544),  # 1
    (0.16475, 0.276, None),
    (0.36356, 0.344, 1.634),
    (2.15911, 0.026, None),
    (INF, 0.151, None),  # 5
    (1.48952, 0.491, 1.514),
    (-0.42266, 0.2, None),
    (INF, 0.3, 1.517),
    (INF, 0.221, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8437091B2/example-2")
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

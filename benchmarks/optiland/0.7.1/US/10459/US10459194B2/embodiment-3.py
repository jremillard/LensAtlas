"""Infrared projection lens, 4 elements, 4.5 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.79251, -0.025483, 0.0035504, 0.042414, -0.11998, 0.0),
    4: (-41.582, 0.20448, 0.0059631, -0.15132, -0.0048274, 0.0),
    5: (12.193, 0.40801, -0.28, 2.1253, -3.8096, 3.9485),
    6: (-8.4044, 0.021216, -1.3395, 7.7099, -11.94, 1.1662),
    7: (0.82126, -2.8399, 10.214, 13.405, -378.61, 872.33),
    8: (-11.612, 6.0132, -47.873, 602.87, -4016.5, 8590.8),
    9: (145.62, 0.28051, -0.89883, 6.3373, -12.18, 6.7973),
    10: (-0.78841, -0.28899, 1.6858, -8.0383, 18.81, -15.526),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.195, None),  # 1
    (INF, -0.195, None),
    (1.24, 0.6, 1.6809),
    (-1.989, 0.044, None),
    (2.749, 0.312, 1.6112),  # 5
    (0.842, 0.473, None),
    (-1.101, 0.223, 1.6112),
    (0.586, 0.583, None),
    (-8.292, 0.573, 1.6112),
    (-0.804, 0.501, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10459194B2/embodiment-3")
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

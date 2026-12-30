"""Camera lens, 5 elements, 16.6941 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.83  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.021, -0.0007937, -1.022e-05, -5.59e-07, 2.308e-08, -3.466e-10),
    2: (-0.173, -0.001073, -1.928e-05, -1.09e-06, 6.519e-08, -1.342e-09),
    9: (92.0, -0.0009882, -6.257e-06, 3.487e-09, -1.567e-08, 1.397e-09),
    10: (63.0, -0.001186, 3.027e-05, -2.05e-06, 1.102e-07, -1.704e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (7.3994, 1.9162, 1.59),  # 1
    (5.774, 1.3327, None),
    (INF, 3.0594, None),
    (-45.7071, 4.7544, 1.62),
    (-11.1557, 0.1, None),  # 5
    (8.846, 3.9974, 1.62),
    (-34.7818, 4.3431, 1.73),
    (9.7807, 2.8527, None),
    (-53.6871, 3.5863, 1.65),
    (-131.2685, 0.9689, None),  # 10
    (INF, 1.05, 1.52),
    (INF, 1.9052, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12105262B2/table-27")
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

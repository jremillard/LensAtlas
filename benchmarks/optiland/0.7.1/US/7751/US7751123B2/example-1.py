"""Phone camera lens with a ceramic front lens, 3 elements, 3.79 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.737772, -0.0191167, -0.268967, 0.397731, -0.165926, 0.0),
    5: (-2.6406, -0.220608, 0.133478, -0.0824039, 0.0221891, 0.000363107),
    6: (-165.444, -0.0604354, 0.0315773, -0.00680383, 0.000463038, 2.47792e-05),
    7: (-10.7971, -0.0688965, 0.0177122, -0.0028172, 0.000174517, 3.80665e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (4.34118, 1.0, 1.9147),  # 1
    (14.16802, 0.59739, None),
    (INF, 0.70797, None),
    (-1.81781, 1.21, 1.53373),
    (-0.98389, 0.099997, None),  # 5
    (4.72134, 0.78, 1.58547),
    (1.67633, 1.865957, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7751123B2/example-1")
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

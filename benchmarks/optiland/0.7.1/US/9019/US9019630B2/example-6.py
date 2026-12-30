"""Miniature camera lens, 3 elements, 2.82 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-2.5966, 0.0852, -0.17422, -1.5943, 3.8075, -8.3689, 0.0),
    2: (50.0, -0.2685, -0.55916, 0.8925, -5.6444, 9.2691, 0.0),
    4: (-0.92304, -0.27793, 0.9285, 8.0479, -28.352, 31.915, 0.0),
    5: (-2.431, -0.23809, 1.1429, 2.301, -4.6121, 2.7556, 0.0),
    6: (-1.3464, -0.36264, 0.15546, -0.022942, -4.967e-06, -0.024323, 0.01359),
    7: (-5.9975, -0.14843, 0.02063, -0.0046808, 0.011411, -0.00918, 0.0020862),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.214, 0.379, 1.566),  # 1
    (136.537, -0.002, None),
    (INF, 0.402, None),
    (-0.828, 0.24, 1.633),
    (-1.13, 0.664, None),  # 5
    (1.712, 0.54, 1.65),
    (1.342, 0.3, None),
    (INF, 0.3, 1.517),
    (INF, 0.421, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9019630B2/example-6")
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

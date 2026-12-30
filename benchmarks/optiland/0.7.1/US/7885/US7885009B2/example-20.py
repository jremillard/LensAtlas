"""Projection lens, 7 elements, 4.8 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.0050854, -0.00049964, 2.1028e-05, -5.0122e-07),
    4: (0.0, 0.0061793, -0.0008088, 2.1413e-05, -7.9539e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (9.938, 0.65, 1.816),  # 1
    (4.534, 1.122, None),
    (8.892, 0.75, 1.834),
    (4.091, 2.005, None),
    (-1003.332, 4.742, 1.9037),  # 5
    (-8.889, 1.936, None),
    (INF, 2.925, None),
    (-34.416, 1.662, 1.883),
    (-9.555, 1.479, None),
    (77.78, 0.6, 1.8467),  # 10
    (5.696, 2.945, 1.497),
    (-10.401, 4.769, None),
    (13.645, 2.582, 1.8348),
    (-67.435, 4.373, None),
    (INF, 0.001493345, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7885009B2/example-20")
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

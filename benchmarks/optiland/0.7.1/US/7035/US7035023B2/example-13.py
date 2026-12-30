"""Miniature camera lens, 3 elements, 4.501 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (4.58606, -0.0901823, -0.137, 0.137663, -0.542601),
    3: (-3.97477, -0.257461, 0.153969, -0.336933, 0.206825),
    4: (-3.58007, -0.55881, 0.942463, -1.28626, 0.747407),
    5: (-0.340282, -0.0674981, 0.128926, -0.0603928, 0.0119873),
    6: (-5.58202, -0.0181477, 0.00445479, -0.00017595, -6.9492e-05),
    7: (-0.435223, -0.0330398, -0.00131791, 0.00116762, -0.000139114),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.1, None),  # 1
    (1.983, 1.25, 1.58913),
    (-1.531, 0.23, None),
    (-0.818, 1.0, 1.81474),
    (-6.455, 0.32, None),  # 5
    (1.388, 1.4, 1.49171),
    (3.852, 1.72, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7035023B2/example-13")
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

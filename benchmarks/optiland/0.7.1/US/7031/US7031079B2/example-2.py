"""Camera lens, 3 elements, 5.403 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.54336, 0.0050687, 0.0008499, -1.3419e-05, 4.5261e-05),
    2: (12.638, 0.012538, -0.0040314, 0.0029052, -0.00063264),
    4: (1.0, -0.017811, -0.044803, 0.025403, -0.0027515),
    5: (-0.71504, -0.00090398, 0.0058812, -0.0040268, 0.0010098),
    6: (-1.0, -0.060414, 0.01591, -0.001085, -9.0198e-05),
    7: (-6.2095, -0.030068, 0.0030856, -0.00017047, 1.0885e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.427, 1.256, 1.58913),  # 1
    (13.824, 0.643, None),
    (INF, 0.972, None),
    (-3.551, 1.64, 1.53048),
    (-1.328, 0.1, None),  # 5
    (-31.222, 1.584, 1.5834),
    (2.125, 0.8, None),
    (INF, 0.5, 1.5168),
    (INF, 0.5308613, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7031079B2/example-2")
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

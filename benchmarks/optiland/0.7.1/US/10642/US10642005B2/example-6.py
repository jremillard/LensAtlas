"""Wide-angle lens, 4 elements, 1 mm, f/4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -0.0843833, -0.105006, -0.0026716),
    4: (0.0, -0.315336, -0.110611, -0.023869),
    5: (-2.059, -0.110973, -0.207461, -0.0067923),
    6: (0.0, -0.0147047, -0.038631, 0.000142218),
    9: (0.0, -0.343961, 0.00865281, -0.00303525),
    10: (0.0, -0.0156693, -0.182646, -3.20979e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (34.13, 0.34, 1.5311),  # 1
    (1.355, 0.84, None),
    (8.564, 0.34, 1.5311),
    (0.805, 0.3, None),
    (0.97, 0.71, 1.585),  # 5
    (-1.246, 0.03, None),
    (INF, 0.06, None),
    (INF, 0.63, None),
    (2.434, 0.9, 1.5311),
    (-16.677, 0.79, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10642005B2/example-6")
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

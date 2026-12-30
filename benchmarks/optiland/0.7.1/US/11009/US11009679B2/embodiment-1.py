"""Infrared projection lens, 3 elements, 5.97 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-69.507, 0.26183, -0.26153, 0.097126, -0.012788, 0.0015759, 0.0023038),
    3: (-6.5824, 0.093099, -0.19801, 0.10107, 0.056492, -0.081979, 0.029121),
    5: (-0.49731, -0.16216, -0.55685, -1.7392, 6.3501, -6.4523, 2.2633),
    6: (-0.80491, -4.8088, -8.4992, -143.01, 2121.2, -13929.0, 37563.0),
    7: (-0.5539, 0.6354, -501.8, 26285.0, -701070.0, 8730400.0, -41319000.0),
    8: (-1.5357, -3.1526, 47.309, -755.92, 6084.4, -24555.0, 39097.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (4.978, 0.724, 1.6237),
    (-1.619, -0.224, None),
    (INF, 0.25, None),
    (0.687, 0.72, 1.6237),  # 5
    (0.193, 1.012, None),
    (-0.334, 0.532, 1.6237),
    (-0.445, 0.499, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11009679B2/embodiment-1")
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

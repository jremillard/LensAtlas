"""Miniature camera lens, 5 elements, 1.8922 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.095  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -0.002756, -0.0003535, -1.616e-05, 1.198e-05, -1.608e-06),
    4: (-200.003, 0.0008959, -0.0006752, 0.0004503, -9.97e-05, 1.074e-06),
    8: (-0.807, -0.001867, -0.038, 0.055, -0.045, 0.013),
    10: (3.359, -0.043, 0.046, -0.014, 0.0004684, 0.0009531),
    11: (-0.285, -0.044, 0.06, -0.056, 0.041, -0.013),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (26.605, 1.45, 1.7),  # 1
    (2.615, 1.604, None),
    (-125.547, 3.284, 1.68),
    (73.522, 1.708, None),
    (4.773, 3.282, 1.59),  # 5
    (-4.773, 0.162, None),
    (INF, -0.074, None),
    (3.451, 1.665, 1.57),
    (-2.438, 0.083, None),
    (-5.183, 0.473, 1.62),  # 10
    (2.309, 1.073, None),
    (INF, 0.21, 1.52),
    (INF, 0.53, None),
    (INF, 0.4, 1.5),
    (INF, 0.2, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11009681B2/table-3")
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

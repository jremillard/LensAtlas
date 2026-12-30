"""Wide-angle lens, 6 elements, 1.077 mm, f/2.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.054  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.0041418, -0.00025227, 4.5632e-06),
    4: (0.0, 0.011635, -0.013295, 0.0071655),
    5: (0.0, -0.015043, -0.0067712, 0.0010319),
    6: (0.0, -0.049215, 0.016202, -0.005007),
    8: (0.0, -0.044369, 0.06178, -0.061856),
    9: (0.0, 0.085705, -0.0081665, -0.078189),
    10: (0.0, -0.00219, -0.0051467, -0.070914),
    11: (0.0, -0.042037, -0.0032857, 0.0071188),
    12: (0.0, -0.042164, -0.0059264, -0.0010007),
    13: (0.0, 0.026213, 0.0033206, 0.00090764),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (11.604, 1.3, 1.589),  # 1
    (3.5, 2.15, None),
    (4015.355, 0.582, 1.544),
    (1.191, 0.923, None),
    (5084.865, 1.923, 1.64),  # 5
    (-3.741, 0.256, None),
    (INF, 0.316, None),
    (1.894, 1.235, 1.544),
    (-1.398, 0.1, None),
    (-1.388, 0.48, 1.64),  # 10
    (2.45, 0.1, None),
    (2.788, 1.455, 1.544),
    (-1.594, 0.893, None),
    (INF, 1.0, 1.5168),
    (INF, 0.3, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10877251B2/table-9")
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

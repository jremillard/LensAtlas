"""Wide-angle lens, 6 elements, 2.3 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.0385, -0.00697, 0.00148, -0.000152),
    4: (0.0, 0.0649, -0.0152, 0.0117, 0.0),
    8: (0.0, -0.00165, 0.000346, -3.91e-05, 7.59e-06),
    9: (-4.19513, -0.0178, 0.00216, -0.000276, 1.78e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (5.343, 0.567, 1.697),  # 1
    (1.8, 1.225, None),
    (-5.095, 0.629, 1.667),
    (-16.447, 0.355, None),
    (INF, 0.073, None),  # 5
    (-19.786, 2.238, 1.618),
    (-2.64, 0.572, None),
    (-7.276, 1.574, 1.533),
    (-2.96, 0.05, None),
    (4.785, 2.685, 1.55),  # 10
    (-4.785, 0.5, 2.104),
    (INF, 1.873, None),
    (INF, 0.21, 1.517),
    (INF, 0.046, None),
    (INF, 0.4, 1.517),  # 15
    (INF, 0.004, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12838417B2/table-9")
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

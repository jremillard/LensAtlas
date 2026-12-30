"""Camera lens, 6 elements, 4.08 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.264, -0.008, 0.002, -0.011, -0.01, 0.034),
    2: (0.0, -0.073, 0.265, -0.513, 0.524, -0.26),
    3: (0.0, -0.17, 0.477, -0.793, 0.732, -0.309),
    4: (-0.359, -0.12, 0.376, -0.514, 0.4, -0.143),
    5: (-6.264, -0.122, 0.081, -0.053, -0.049, 0.0),
    6: (1.931, -0.196, 0.015, 0.026, -0.059, 0.0),
    7: (0.0, -0.193, -0.005, -0.143, 0.32, -0.207),
    8: (0.0, 0.008, -0.005, -0.09, 0.137, -0.05),
    9: (-3.133, 0.031, -0.035, -0.013, 0.047, -0.044),
    10: (-2.7, 0.01, -0.015, 0.015, -0.001, -0.006),
    11: (2.421, -0.214, 0.094, -0.024, 0.003, 0.0),
    12: (-6.412, -0.07, 0.025, -0.006, 0.001, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.5579, 0.524, 1.546),  # 1
    (52.8207, 0.1, None),
    (4.1293, 0.265, 1.639),
    (1.8117, 0.328, None),
    (31.2499, 0.468, 1.546),  # 5
    (19.7761, 0.152, None),
    (-18.8115, 0.468, 1.546),
    (-1.8607, 0.2, None),
    (-1.1485, 0.374, 1.641),
    (-1.4518, 0.379, None),  # 10
    (5.3377, 0.81, 1.546),
    (1.5809, 0.23, None),
    (INF, 0.3, 1.519),
    (INF, 0.3972, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9429736B2/embodiment-2")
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

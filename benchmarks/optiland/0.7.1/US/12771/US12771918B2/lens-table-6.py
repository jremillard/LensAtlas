"""Camera lens, 9 elements, 9 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.45  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-7.28, 0.000301, -4.2e-05, 1e-06, -1.11e-08, 4.55e-11),
    2: (-0.253, -0.00176, -7e-06, 1e-06, -2.97e-08, 2.52e-10),
    3: (0.0, 0.000554, -2.5e-05, 0.0, 0.0, 0.0),
    4: (0.0, 0.00083, -4.8e-05, 0.0, 0.0, 0.0),
    8: (0.0, -0.00018, 3e-06, 0.0, 0.0, 0.0),
    9: (0.0, -0.000133, 7e-06, 0.0, 0.0, 0.0),
    12: (0.0, -0.000457, 1e-06, 0.0, 0.0, 0.0),
    13: (0.0, 0.000303, 2e-06, 0.0, 0.0, 0.0),
    17: (0.0, -0.000134, 3.7e-05, -2e-06, 7.62e-08, -9.25e-10),
    18: (0.0, -0.00385, 0.000242, -9e-06, 2.16e-07, -2.15e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (9.329, 3.528, 1.689),  # 1
    (6.892, 0.956, None),
    (19.754, 2.204, 1.639),
    (7.769, 2.107, None),
    (-9.319, 4.461, 1.788),  # 5
    (-9.577, 4.08, None),
    (INF, 0.2, None),
    (8.656, 1.411, 1.537),
    (-74.186, 2.078, None),
    (14.931, 2.2, 1.528),  # 10
    (-9.464, 0.203, None),
    (-11.375, 1.296, 1.537),
    (8.543, 0.553, None),
    (8.439, 3.758, 1.595),
    (-6.746, 1.0, 1.762),  # 15
    (11.981, 0.2, None),
    (11.562, 2.978, 1.693),
    (-89.37, 1.2, None),
    (INF, 0.58, 1.517),
    (INF, 0.15, None),  # 20
    (INF, 0.5, 1.517),
    (INF, 0.54, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12771918B2/lens-table-6")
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

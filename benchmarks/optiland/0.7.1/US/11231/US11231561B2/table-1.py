"""Wide-angle lens, 8 elements, 1.574 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.079  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, -0.003212063, 9.51408e-05, -1.138907e-06, -1.86512e-08, 0.0, 0.0),
    4: (-0.58469803, 0.001537786, -0.001067514, 3.593001e-06, 0.0, 0.0, 0.0),
    5: (0.0, 0.00500712, -0.0002332544, 0.0001323046, 0.0, 0.0, 0.0),
    6: (0.0, 0.008551587, -0.002371804, 0.001184827, -0.0001454256, 0.0, 0.0),
    9: (0.0, -0.00817323, -0.001237787, -0.0001891273, 0.0, 0.0, 0.0),
    10: (-0.014941829, 0.005043637, -0.0003462408, 5.52684e-05, 0.0, 0.0, 0.0),
    11: (0.0, 0.002779169, 0.0001548943, 0.0, 0.0, 0.0, 0.0),
    12: (-0.2095437, 0.006975202, 0.0001125342, -0.0001626998, 0.0, 0.0, 0.0),
    13: (-0.2095437, 0.009975202, 0.0001125342, -0.0001626998, 0.0, 0.0, 0.0),
    14: (0.0, 0.02363654, -0.004434208, 0.000640475, -2.956144e-05, 0.0, 0.0),
    15: (0.0, 0.01150292, -0.002329412, 5.690953e-05, 0.0, 0.0, 0.0),
    16: (0.0, -0.01331737, 0.003993663, -0.0009674284, 9.632779e-05, -3.320306e-06, 6.930747e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (15.991, 1.0, 1.804),  # 1
    (4.378, 2.564, None),
    (15.662, 1.281, 1.545),
    (1.861, 1.717, None),
    (42.187, 2.565, 1.661),  # 5
    (-5.885, 0.545, None),
    (INF, 0.03, None),
    (INF, 0.497, None),
    (-23.411, 1.919, 1.553),
    (-2.531, 0.172, None),  # 10
    (26.652, 1.594, 1.661),
    (2.44, 0.02, 1.502),
    (2.44, 2.977, 1.545),
    (-3.973, 0.1, None),
    (-11.079, 0.63, 1.545),  # 15
    (-81.773, 0.1, None),
    (INF, 0.7, 1.517),
    (INF, 1.588, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11231561B2/table-1")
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

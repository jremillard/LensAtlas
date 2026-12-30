"""Camera lens, 5 elements, 16.388 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.81  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (1.1556, 0.00022647, 9.1918e-06, 6.857e-08, 3.3074e-09, -4.1232e-11),
    2: (0.3357, 0.00017024, 5.4228e-06, -3.4714e-08, 3.6235e-09, -6.089e-11),
    9: (-68.3375, -0.00019147, -1.0386e-06, -6.1328e-07, 3.6869e-08, -8.2564e-10),
    10: (-200.0, 6.119e-05, -7.8046e-07, -3.3757e-07, 2.1435e-08, -3.7813e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-9.5055, 2.5773, 1.64),  # 1
    (-11.4787, -0.4026, None),
    (INF, 6.7944, None),
    (36.0534, 2.5237, 1.62),
    (-14.8715, 0.1229, None),  # 5
    (10.1469, 3.529, 1.62),
    (-24.5102, 2.5312, 1.67),
    (6.9964, 2.635, None),
    (-75.5511, 4.3567, 1.74),
    (-246.5983, 1.0087, None),  # 10
    (INF, 1.05, 1.52),
    (INF, 3.5664, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12422649B2/table-33")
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

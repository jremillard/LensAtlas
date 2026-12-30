"""Wide-angle wafer lens, 1.31 mm f/3.2, 91 degrees, example 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.066  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.9867, -0.0168, -0.0786, 0.163, -0.1001, 0.0),
    4: (-0.2828, -0.0594, 0.421, -1.1849, 6.426, 0.0),
    9: (0.0, 0.8856, -3.443, 84.7944, -357.5598, 0.0),
    10: (-11.0167, -0.1289, -0.4469, 0.2443, -0.9895, 0.0091),
    14: (9.1209, 0.3333, -0.9361, 0.8047, -0.4406, 0.0602),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.3, 1.517),  # 1
    (INF, 0.02, 1.511),
    (1.102, 0.94, None),
    (0.596, 0.229, 1.52),
    (INF, 0.0, None),  # 5
    (INF, 0.3, 1.517),
    (INF, 0.0, None),
    (INF, 0.12, 1.595),
    (3.165, 0.581, None),
    (1.867, 0.066, 1.511),  # 10
    (INF, 0.0, None),
    (INF, 0.3, 1.517),
    (INF, 0.129, 1.511),
    (8.882, 0.363, None),
    (INF, 0.4, 1.517),  # 15
    (INF, 0.04, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8922913B2/table-1")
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

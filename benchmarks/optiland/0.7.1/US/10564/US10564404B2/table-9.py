"""Camera lens, 9 elements, 0.85 mm, f/1.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.043  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 0.01693505, -0.00561877, 0.001102048, -0.0001097124, 4.200695e-06),
    4: (-1.0, 0.01883581, 0.001241509, -0.003958115, 0.001820494, -0.0002225921),
    7: (0.0, -0.007627915, 0.0005479538, -0.0002609108, 0.0, 0.0),
    8: (-1.0, -0.001037569, -0.0003243341, 0.0, 0.0, 0.0),
    17: (0.0, -0.01164093, 0.0001534594, -6.081609e-05, 2.241342e-06, 0.0),
    18: (0.0, 0.02066767, -0.005400408, 0.001003558, -6.124753e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (11.685, 1.0, 1.804),  # 1
    (3.0, 1.19, None),
    (30.0, 0.55, 1.74),
    (2.5, 2.33, None),
    (-2.8, 0.65, 1.881),  # 5
    (-93.579, 0.81, None),
    (4.964, 1.84, 1.805),
    (-4.815, 0.34, None),
    (INF, 0.2, None),
    (INF, 1.6, 2.001),  # 10
    (INF, 1.6, 2.001),
    (INF, 0.8, None),
    (3.354, 2.1, 1.657),
    (-2.736, 0.03, None),
    (-2.628, 0.4, 1.915),  # 15
    (5.419, 0.16, None),
    (2.623, 2.3, 1.687),
    (-3.947, 0.76, None),
    (INF, 0.11, 1.517),
    (INF, 0.48155, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10564404B2/table-9")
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

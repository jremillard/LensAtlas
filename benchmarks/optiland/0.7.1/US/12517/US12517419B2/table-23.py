"""Camera lens, 3 elements, 21 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    4: (88.493, -0.0002, -6e-05),
    5: (-10.109, 0.002, -0.0002),
    6: (-4.311, -0.0005, -0.0001),
    7: (-1.187, -0.003, 0.0002),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (5.364, 2.0, 1.498),
    (-19.328, 0.3, None),
    (-85.135, 0.703, 1.537),
    (21.371, 0.3, None),  # 5
    (5.133, 0.625, 1.571),
    (3.104, 1.0, None),
    (INF, 2.5, 1.519),
    (INF, 14.0, 1.519),
    (INF, 3.5, 1.519),  # 10
    (INF, 0.5, None),
    (INF, 0.21, 1.519),
    (INF, 0.097, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12517419B2/table-23")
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

"""Camera lens, 3 elements, 19 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.95  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    4: (12.825, -0.0003, -3e-05),
    5: (0.813, 0.0007, 0.0002),
    6: (2.284, 0.0006, 0.0002),
    7: (7.525, 0.0003, -8e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (5.513, 2.0, 1.498),
    (58.302, 0.5, None),
    (16.16, 0.737, 1.62),
    (6.717, 0.173, None),  # 5
    (8.479, 1.562, 1.677),
    (8.849, 1.0, None),
    (INF, 2.5, 1.519),
    (INF, 11.5, 1.519),
    (INF, 3.0, 1.519),  # 10
    (INF, 0.5, None),
    (INF, 0.21, 1.519),
    (INF, 0.1, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12517419B2/table-7")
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

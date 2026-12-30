"""Camera lens, 3 elements, 100 mm, f/4.68. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -4.7627e-07, 1.1484e-08, 5.1955e-12, -3.4233e-13, 1.6985e-15),
    4: (0.0, 1.6966e-06, -1.7162e-07, 5.6388e-09, -6.4267e-11, 2.7802e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (21.1529, 11.6159, 1.49241),  # 1
    (78.5132, 2.2529, None),
    (-78.4187, 3.4552, 1.58423),
    (19.541, 2.9318, None),
    (32.5892, 6.1552, 1.58423),  # 5
    (-73.1826, 0.691, None),
    (INF, 75.86196, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5754347A/embodiment-8")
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
out["f3_over_f"] = None  # this program cannot calculate it
print(json.dumps(out))

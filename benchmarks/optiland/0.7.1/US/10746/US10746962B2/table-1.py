"""Camera lens, 5 elements, 4.8 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    9: (2.221677, -0.0066961822, 0.0004582483, 0.0003851286, -0.00014718713, -3.89594e-05),
    10: (0.08071, 0.00387872, -0.0004004942, 0.0003734137, -6.496614e-05, 7.588872e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-13.11, 0.8, 1.5168),  # 1
    (4.08, 2.91207, None),
    (8.68, 4.53, 1.804),
    (-8.99, 0.3, None),
    (INF, -0.25, None),  # 5
    (6.94, 2.9, 1.804),
    (-4.2, 0.6, 1.8466),
    (7.95, 1.142021, None),
    (-3.9, 1.8, 1.5119),
    (-2.67, 0.1, None),  # 10
    (INF, 0.55, 1.5168),
    (INF, 2.956878, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10746962B2/table-1")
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

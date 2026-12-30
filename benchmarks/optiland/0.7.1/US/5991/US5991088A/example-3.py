"""Illumination lens of a lithography machine with an aspheric plate, 190.026 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 2.13327e-07, -7.47283e-12, -8.31892e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 83.1, None),  # 1
    (97.613, 8.0, 1.508456),
    (76.0, 13.66, None),
    (103.0, 23.0, 1.508456),
    (785.867, 0.5, None),  # 5
    (114.768, 8.0, 1.508456),
    (119.135, 146.49, None),
    (174.495, 39.5, 1.508456),
    (-172.705, 25.2, None),
    (INF, 8.0, 1.508456),  # 10
    (INF, 5.3, None),
    (-4968.018, 7.0, 1.508456),
    (407.594, 15.4, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5991088A/example-3")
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

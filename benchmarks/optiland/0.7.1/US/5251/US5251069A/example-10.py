"""Camera lens, 5 elements, 20.04 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.1214, -0.000248877, 1.27657e-06, -1.00934e-09),
    10: (-0.087, -0.000263181, 4.3894e-07, -6.38612e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (7.5, 3.26, 1.48749),  # 1
    (4.746, 2.58, None),
    (11.113, 1.96, 1.804),
    (-35.721, 0.85, None),
    (-162.033, 2.55, 1.84666),  # 5
    (12.416, 1.39, None),
    (-13.297, 2.28, 1.7725),
    (-7.268, 15.2, None),
    (18.69, 2.0, 1.49176),
    (13.737, 2.83898, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5251069A/example-10")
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

"""Cinema projection lens with an aspheric plate, 82.5 mm, F/1.7. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 6.99617e-08, -6.58553e-11, -7.15742e-14, -3.5e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 2.0, 1.518726),  # 1
    (INF, 0.2, None),
    (63.451, 6.44, 1.758444),
    (1023.382, 3.18, None),
    (62.544, 8.9, 1.758444),  # 5
    (562.587, 0.86, None),
    (-442.014, 12.47, 1.677654),
    (31.829, 10.52, None),
    (-33.125, 3.38, 1.677654),
    (283.488, 2.71, None),  # 10
    (-171.729, 7.65, 1.73235),
    (-42.288, 0.11, None),
    (92.95, 10.49, 1.73235),
    (-85.084, 49.23487, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6989937B2/example-2")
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

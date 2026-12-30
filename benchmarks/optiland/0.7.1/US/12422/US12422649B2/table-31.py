"""Camera lens, 5 elements, 13.972 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.69  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (1.1417, 0.00022659, 8.1071e-06, 5.7623e-08, 1.4335e-09, 3.1912e-11),
    2: (0.4248, 0.00015838, 5.3593e-06, -4.6926e-08, 3.5064e-09, -6.482e-11),
    9: (16.9736, -0.00029068, -9.2706e-06, -6.8221e-07, 3.812e-08, -1.7576e-09),
    10: (42.919, -0.00015483, -1.5656e-05, -3.0863e-07, 1.1839e-08, -1.2314e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-9.4041, 2.0, 1.59),  # 1
    (-11.3007, -0.4026, None),
    (INF, 5.9546, None),
    (28.142, 3.33, 1.62),
    (-17.458, 0.1, None),  # 5
    (9.97, 3.61, 1.62),
    (-23.39, 2.5, 1.67),
    (7.0, 2.6432, None),
    (19.9963, 4.4, 1.69),
    (31.2574, 1.0, None),  # 10
    (INF, 1.05, 1.52),
    (INF, 1.7744, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12422649B2/table-31")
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

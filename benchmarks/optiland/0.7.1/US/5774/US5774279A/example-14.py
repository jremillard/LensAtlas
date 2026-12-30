"""Camera lens, 7 elements, 3.83 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.000456784, -4.69333e-05, 3.99426e-06, -1.16466e-07),
    6: (0.0, 0.000863548, -8.72028e-07, 1.72446e-06, 0.0),
    13: (0.0, 0.00288614, 4.93029e-06, -2.33918e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-7.093, 1.2, 1.492),  # 1
    (4.019, 2.5, None),
    (INF, 1.7, 1.492),
    (INF, 1.0, None),
    (-93.264, 2.0, 1.492),  # 5
    (-4.571, 2.0, None),
    (INF, 2.0, None),
    (5.128, 2.4, 1.48749),
    (-9.832, 0.5, None),
    (-6.473, 1.2, 1.583),  # 10
    (4.609, 0.3, None),
    (5.971, 2.6, 1.492),
    (-4.211, 1.0, None),
    (INF, 1.0, 1.51633),
    (INF, 3.098559, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5774279A/example-14")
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

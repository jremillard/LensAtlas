"""Projection lens, 5 elements, 22.921 mm, f/3.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 4.1812e-06, -9.3547e-11, 2.9535e-12),
    2: (0.0, -7.0183e-06, -7.7641e-09, 2.8964e-12),
    3: (0.0, -7.2215e-07, -6.4168e-09, 1.9658e-10),
    4: (0.0, 8.9861e-06, 4.6568e-08, 1.4711e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (243.6674, 2.0, 1.49084),  # 1
    (20.1085, 65.0, None),
    (-33.0, 5.0, 1.49084),
    (-30.0, 6.0, None),
    (124.6687, 17.0, 1.5168),  # 5
    (-33.7344, 10.0, None),
    (104.4933, 1.5, 1.805189),
    (26.9614, 17.0, 1.5168),
    (-87.7359, 46.3758, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5822128A/embodiment-1")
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

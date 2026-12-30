"""Camera lens, 4 elements, 2.1 mm, f/0.9895. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-1.0, -0.0438, 0.43475, -0.9248, 1.04091, -0.44),
    7: (-5.1599, -0.5809, 1.49026, -1.9672, 1.30011, -0.3324),
    9: (-1.0, -0.0755, 0.24444, -0.2012, 0.05553, -0.0049),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.102, None),  # 1
    (1.301, 0.637, 1.535),
    (1.54, 0.188, None),
    (2.248, 0.405, 1.535),
    (-10.384, 0.271, None),  # 5
    (-1.689, 0.67, 1.535),
    (-0.639, 0.1, None),
    (-2.43, 0.53, 1.535),
    (4.608, 0.5, None),
    (INF, 0.107, 1.508),  # 10
    (INF, 0.102, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11092781B2/example-1")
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

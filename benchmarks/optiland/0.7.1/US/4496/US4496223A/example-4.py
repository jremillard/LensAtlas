"""Camera lens with a long-focus front part, 3 elements, f 1.46 times the rear lens. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.073  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 5.17, 151.0, -90000.0, 8380000.0, -296000000.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.275, 0.085, 1.652),  # 1
    (0.8383, 0.1449, None),
    (-1.199, 0.01, 1.592),
    (0.2816, 0.04, None),
    (0.1824, 0.0306, 1.4917),  # 5
    (0.2739, 0.9940842, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4496223A/example-4")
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

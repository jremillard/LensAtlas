"""Camera lens, 4 elements, 1 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.9169, 1.4356, -2.6572, 2.2752, 26.15),
    2: (-1.1022, 0.8857, -1.573, -16.11, 114.55),
    6: (-3.203, 1.697, -7.9263, 24.798, -158.44),
    7: (-0.9055, 2.351, -3.186, 9.3429, 20.551),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-0.3891, 0.278, 1.58362),  # 1
    (-0.4371, 0.361, None),
    (INF, 0.071, None),
    (56.8708, 0.627, 1.497),
    (-0.5918, 0.179, None),  # 5
    (-1.8076, 0.269, 1.58362),
    (-2.6742, 0.695, None),
    (INF, 0.098, 1.5168),
    (INF, 0.001615532, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6775072B2/example-1")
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

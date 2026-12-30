"""Very small disc lens for direct laser light, NA 0.62. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.65  # um
STOP = 3
EPD = 0.028  # no value depends on it
DISTANCE = 1.44  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.59518, -0.4157, -0.69675, -4.7751, -4.042),
    5: (-10.123, 0.98571, -6.4146, 26.54, -44.01),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 3.5, 1.5141),  # 1
    (INF, 0.1, None),
    (INF, 0.0, None),
    (0.3669, 0.45, 1.4989),
    (-0.7303, 0.43, None),  # 5
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6597519B2/example-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
print(json.dumps(out))

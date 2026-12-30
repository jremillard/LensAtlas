"""Camera lens, 4 elements, 1 mm, f/6.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A2, A4
    1: (0.07, -0.068, 0.393),
    3: (-0.068, 0.019, -0.542),
    4: (0.143, -0.09, 1.643),
    5: (0.143, 0.09, -1.643),
    6: (-0.068, -0.019, 0.542),
    8: (0.07, 0.068, -0.393),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.21395, 0.094, 1.491),  # 1
    (1.0009, 0.008, None),
    (0.324992, 0.041, 1.584),
    (0.161917, 0.089, None),
    (-0.161917, 0.041, 1.584),  # 5
    (-0.324992, 0.005, None),
    (-1.0009, 0.094, 1.491),
    (-0.21395, 0.7939209, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4015897A/example-9")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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

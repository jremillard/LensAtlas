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
    1: (0.074, -0.064, 0.514),
    3: (-0.125, -0.049, -1.885),
    4: (0.147, -0.067, 2.623),
    5: (0.147, 0.067, -2.623),
    6: (-0.125, 0.049, 1.885),
    8: (0.074, 0.064, -0.514),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.208551, 0.092, 1.491),  # 1
    (1.055, 0.009, None),
    (0.324044, 0.04, 1.592),
    (0.16284, 0.087, None),
    (-0.16284, 0.04, 1.592),  # 5
    (-0.324044, 0.005, None),
    (-1.055, 0.092, 1.491),
    (-0.208551, 0.7954944, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4015897A/example-8")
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

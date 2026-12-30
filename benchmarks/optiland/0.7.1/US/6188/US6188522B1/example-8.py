"""Projection lens, 10 elements, 40.71 mm, f/3.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 4.90005e-06, 0.0, 0.0, 0.0),
    14: (0.0, 2.97306e-05, 5.67811e-08, 2.12862e-10, -5.60088e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-37.82, 2.0, 1.497),  # 1
    (12.676, 5.6, 1.50137),
    (-55.012, 1.3, None),
    (204.097, 4.0, 1.7495),
    (-68.884, 1.5, 1.76182),  # 5
    (82.4, 1.0, None),
    (64.956, 4.0, 1.688893),
    (-49.121, 4.5, None),
    (INF, 10.0, None),
    (-11.222, 2.0, 1.78472),  # 10
    (-83.959, 7.1, 1.62299),
    (-14.648, 5.5, None),
    (-21.545, 4.2, 1.51645),
    (-22.559, 0.5, None),
    (-51.388, 13.3, 1.62299),  # 15
    (-21.832, 5.2, None),
    (INF, 31.5, 1.5168),
    (INF, 19.34894, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6188522B1/example-8")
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

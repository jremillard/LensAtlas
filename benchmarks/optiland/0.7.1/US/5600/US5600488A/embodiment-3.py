"""Projection lens, 6 elements, 35 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    10: (-1.0, 5.89e-07, -3.7444e-10),
    11: (-1.0, 2.3236e-07, -1.2297e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (13.319, 4.28, 1.51633),  # 1
    (144.693, 0.95, 1.54072),
    (12.51, 0.98, None),
    (26.272, 1.44, 1.762),
    (52.29, 0.66, None),  # 5
    (INF, 6.42, None),
    (-214.623, 10.46, 1.58913),
    (-15.401, 1.14, 1.84666),
    (-25.719, 18.21, None),
    (-179.588, 1.9, 1.49176),  # 10
    (-16.786, 7.543344, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5600488A/embodiment-3")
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

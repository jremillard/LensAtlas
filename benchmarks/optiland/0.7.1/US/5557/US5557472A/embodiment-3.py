"""Camera lens, 8 elements, 12.3 mm, f/0.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.61  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, -4.7153e-05, -3.9021e-07, 6.1389e-10, -4.1184e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (20.568, 5.52, 1.834),  # 1
    (-793.963, 0.42, None),
    (68.425, 2.05, 1.48749),
    (22.481, 1.73, None),
    (-2053.281, 2.48, 1.51633),  # 5
    (8.157, 4.12, None),
    (-7.569, 2.97, 1.84666),
    (-11.432, 4.04, None),
    (-42.945, 2.0, 1.84666),
    (17.629, 8.62, 1.741),  # 10
    (-19.861, 0.1, None),
    (15.682, 10.0, 1.51633),
    (-285.637, 2.05, None),
    (16.798, 6.12, 1.59015),
    (-99.641, 5.0, None),  # 15
    (INF, 6.0, 1.49782),
    (INF, -0.008081, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5557472A/embodiment-3")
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

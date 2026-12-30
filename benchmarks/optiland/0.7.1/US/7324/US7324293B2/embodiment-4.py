"""Camera lens, 8 elements, 20.6 mm, f/3.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 3.1989e-05, -3.2959e-08, 1.162e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (35.085, 2.36, 1.66672),  # 1
    (132.629, 0.1, None),
    (17.984, 1.2, 1.778),
    (7.824, 4.57, None),
    (46.388, 1.2, 1.788),  # 5
    (9.486, 1.81, None),
    (15.715, 2.93, 1.76182),
    (-54.289, 4.94, None),
    (247.462, 2.18, 1.58313),
    (-22.838, 1.5, 1.80518),  # 10
    (34.59, 0.82, None),
    (-192.776, 2.87, 1.497),
    (-10.72, 0.1, None),
    (-74.221, 1.94, 1.6968),
    (-20.527, 37.558903, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7324293B2/embodiment-4")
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

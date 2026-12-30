"""Wide-angle lens, 15 elements, 14.35 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 0.72  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 3.976e-06, 1.263e-09, -2.7537e-12, 2.4877e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (54.44, 10.0, 1.6031),  # 1
    (74.7, 0.15, None),
    (69.06, 1.0, 1.4901),
    (46.51, 2.1, 1.6935),
    (23.65, 9.7, None),  # 5
    (35.73, 1.7, 1.6975),
    (20.19, 6.5, None),
    (36.87, 1.3, 1.6935),
    (17.93, 5.98, None),
    (INF, 1.5, 1.5163),  # 10
    (INF, 0.8, None),
    (92.51, 1.5, 1.6935),
    (13.72, 7.4, 1.5927),
    (-57.13, 0.15, None),
    (36.26, 0.9, 1.7725),  # 15
    (11.6, 1.14, None),
    (14.6, 6.0, 1.5827),
    (38595.14, 2.5, None),
    (1497.79, 4.0, 1.5927),
    (-13.85, 1.4, 1.5891),  # 20
    (-28.0, 0.15, None),
    (165.28, 5.55, 1.8052),
    (45.85, 1.65, None),
    (-65.69, 0.8, 1.9229),
    (38.31, 5.85, 1.4875),  # 25
    (-16.37, 0.15, None),
    (11987.53, 3.5, 1.7725),
    (-31.01, 37.262332, None),  # 28
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4431273A/embodiment-2")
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

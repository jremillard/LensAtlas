"""Camera lens, 10 elements, 28.46 mm, f/2.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d19
    1: (1.892, 2.557, 36.887576),
    2: (0.499, 0.5, 42.037528),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    19: (0.0, 8.7437e-06, 5.6152e-09, 6.7629e-11, -1.6419e-13),
}  # fmt: skip


def rows(d4, d11, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (75.7514, 2.26, 1.804),  # 1
        (24.126, 7.4835, None),
        (85.6536, 3.9, 1.84666),
        (-194.0425, d4, None),
        (37.9213, 1.9, 1.60311),  # 5
        (18.2718, 7.4312, None),
        (-36.9432, 1.8, 1.64769),
        (124.2881, 0.15, None),
        (36.3045, 6.8998, 1.804),
        (-27.7305, 2.0, 1.80518),  # 10
        (-43.5392, d11, None),
        (28.7501, 2.8, 1.804),
        (45.4702, 7.7668, None),
        (INF, 5.4718, None),
        (-18.4881, 2.5828, 1.84666),  # 15
        (-58.2185, 4.5941, 1.6968),
        (-21.2134, 0.15, None),
        (601.7135, 3.9998, 1.816),
        (-50.7445, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5559638A/embodiment-4")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
print(json.dumps(out))

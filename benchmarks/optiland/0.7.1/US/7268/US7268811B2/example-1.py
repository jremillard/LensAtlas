"""Zoom lens, 9 elements, 28.9 to 101.34 mm, f/3.94 to 5.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d14, d18
    1: (3.2, 19.43, 6.88, 39.945914),
    2: (13.45, 10.32, 3.12, 52.251887),
    3: (32.71, 2.6, 0.8, 64.596114),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (4.95456, 6.51495e-05, 3.35704e-07, -6.10368e-10, 4.11143e-12),
}  # fmt: skip


def rows(d3, d9, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (54.954, 7.56, 1.696797),  # 1
        (-156.182, 2.1, 1.84666),
        (491.197, d3, None),
        (186.82, 1.4, 1.743198),
        (14.409, 5.33, None),  # 5
        (-55.736, 1.1, 1.712995),
        (32.14, 0.12, None),
        (24.075, 3.39, 1.84666),
        (589.61, d9, None),
        (INF, 0.4, None),  # 10
        (36.407, 2.41, 1.696797),
        (-67.562, 0.41, None),
        (-33.746, 1.0, 1.84666),
        (-259.038, d14, None),
        (18.494, 4.31, 1.48749),  # 15
        (-58.235, 9.2, None),
        (-26.938, 1.8, 1.58306),
        (-46.439, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7268811B2/example-1")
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

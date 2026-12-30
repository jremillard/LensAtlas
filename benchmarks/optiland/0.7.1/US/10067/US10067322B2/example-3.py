"""Camera lens, 11 elements, 34.4 mm, f/1.45. Optiland 0.7.1.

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

POSITIONS = {  # d8, d13, d21
    1: (5.66, 8.15, 39.05),
    2: (5.08, 7.99, 39.79),
    3: (4.61, 7.84, 40.41),
    4: (3.37, 7.32, 42.17),
    5: (1.36, 6.05, 45.45),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -3.19409e-06, -2.62532e-09, -3.27178e-12, 6.19827e-15, -7.76719e-18),
    20: (0.0, -6.897e-06, -6.69346e-10, -5.1536e-12, 2.55311e-15, 0.0),
}  # fmt: skip


def rows(d8, d13, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (-700.505, 2.62, 1.69895),  # 1
        (32.576, 8.34, None),
        (136.865, 3.56, 2.001),
        (-1317.089, 0.26, None),
        (145.725, 3.43, 1.58313),  # 5
        (45.072, 8.39, None),
        (81.709, 5.43, 1.91082),
        (-240.566, d8, None),
        (43.026, 5.48, 1.91082),
        (7621.861, 4.55, None),  # 10
        (95.284, 2.96, 1.59522),
        (-244.543, 1.53, 1.74077),
        (33.283, d13, None),
        (INF, 7.67, None),
        (-19.692, 1.64, 1.84666),  # 15
        (-652.845, 4.03, 1.881),
        (-47.159, 1.34, None),
        (106.269, 7.23, 1.59522),
        (-33.447, 0.15, None),
        (-135.606, 3.98, 1.854),  # 20
        (-43.58, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10067322B2/example-3")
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

"""Tenfold zoom lens, f = 1 to 10 mm (scaled). Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d15, d21
    1: (0.306, 4.0967, 1.7992, 1.5444),
    2: (2.637, 1.3752, 0.1945, 3.1478),
    3: (3.8624, 0.5093, 0.1657, 3.1857),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -0.00649387, 0.0126541, -0.00549496, 0.00097763),
    11: (0.0, -0.0616536, -0.0216113, -0.00476662, -0.0238882),
    16: (0.0, -0.0146421, -0.00799711, -0.00155952, 0.0117097),
}  # fmt: skip


def rows(d5, d11, d15, d21):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (9.532, 0.204, 1.7552),  # 1
        (4.092, 0.848, 1.6968),
        (51.746, 0.025, None),
        (4.793, 0.548, 1.6968),
        (12.705, d5, None),  # 5
        (-29.608, 0.132, 1.58913),
        (0.938, 0.695, None),
        (-8.802, 0.119, 1.58913),
        (1.422, 0.424, 1.78472),
        (16.002, 0.005, 1.52),  # 10
        (3.383, d11, None),
        (INF, 0.102, None),
        (2.767, 0.339, 1.58913),
        (-1.357, 0.119, 1.70154),
        (-7.846, d15, None),  # 15
        (4.982, 0.005, 1.52),
        (5.177, 0.373, 1.62041),
        (-3.995, 0.036, None),
        (1.359, 0.39, 1.6516),
        (336.4, 0.119, 1.6727),  # 20
        (0.953, d21, None),
        (-17.554, 0.305, 1.48749),
        (-2.492, 0.104, None),
        (INF, 0.17, 1.5168),
        (INF, 0.2534646, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7092169B1/example-1")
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

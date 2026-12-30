"""Zoom lens, 11 elements, 50 to 34 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d23
    1: (2.0, 15.118, -0.002874),
    2: (16.909, 8.809, -0.00183),
    3: (38.834, 2.5, -0.000995),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (1.0, 2.4785e-06, 1.6525e-09, 2.3102e-12, 2.6012e-15),
    19: (0.0, 1.4686e-06, 1.3387e-09, -1.1972e-12, 1.3612e-15),
}  # fmt: skip


def rows(d6, d11, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (106.908, 3.3, 1.497),  # 1
        (24.944, 7.3, None),
        (41.729, 4.8, 1.493),
        (38.766, 23.6, None),
        (-25.291, 7.3, 1.62041),  # 5
        (-27.691, d6, None),
        (-256.692, 3.0, 1.80518),
        (72.634, 8.8, 1.6779),
        (-72.634, 0.25, None),
        (54.148, 6.2, 1.6779),  # 10
        (-1697.908, d11, None),
        (INF, 1.8, None),
        (-130.819, 2.7, 1.7545),
        (38.15, 5.5, 1.8335),
        (90.019, 52.0, None),  # 15
        (10234.368, 3.0, 1.84666),
        (66.033, 2.8, None),
        (81.606, 7.5, 1.493),
        (-120.968, 0.3, None),
        (76.088, 12.0, 1.497),  # 20
        (-56.82, 48.042, None),
        (INF, 35.5, 1.5168),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6014267A/embodiment-2")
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

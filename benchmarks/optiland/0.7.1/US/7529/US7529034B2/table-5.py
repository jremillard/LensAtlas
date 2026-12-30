"""Zoom projection lens, 16 elements, 15.94 to 30.85 mm, f/2.29 to 3.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d9, d13, d27, d31
    1: (2.73, 28.38, 34.0, 0.4772723),
    2: (2.73, 12.29, 44.11, 0.4791842),
    3: (2.73, 0.79, 58.13, 0.4658495),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-3.59128, 4.35781e-05, -8.78977e-08, 1.32926e-09, -8.46794e-12, 2.87098e-14),
}  # fmt: skip


def rows(d9, d13, d27, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (48.171, 2.0, 1.80139),  # 1
        (13.341, 8.42, None),
        (-23.394, 1.0, 1.835),
        (160.32, 4.05, 1.68893),
        (-17.249, 0.99, None),  # 5
        (-13.375, 1.4, 1.834),
        (-32.894, 0.2, None),
        (-1418.468, 2.58, 1.68893),
        (-36.354, d9, None),
        (-20.207, 1.4, 1.71736),  # 10
        (-24.219, 0.2, None),
        (-208.066, 1.86, 1.72342),
        (-62.448, d13, None),
        (344.533, 3.61, 1.5924),
        (-41.839, 0.2, None),  # 15
        (31.495, 5.76, 1.497),
        (-34.743, 1.4, 1.72),
        (-120.584, 2.53, None),
        (-39.047, 1.4, 1.6968),
        (-126.866, 11.55, None),  # 20
        (-146.352, 2.87, 1.62004),
        (-33.336, 0.2, None),
        (121.732, 1.4, 2.0816),
        (20.14, 5.5, 1.48749),
        (-78.168, 0.2, None),  # 25
        (67.351, 2.26, 1.834),
        (-2544.352, d27, None),
        (-100.0, 3.0, 1.7433),
        (-44.0, 0.66, None),
        (INF, 3.0, 1.48745),  # 30
        (INF, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7529034B2/table-5")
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

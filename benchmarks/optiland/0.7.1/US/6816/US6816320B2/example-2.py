"""Zoom projection lens, 19.2 to 22.9 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.96  # no value depends on it

POSITIONS = {  # d7, d9, d11, d16
    1: (2.06, 10.63, 25.65, 0.55),
    2: (1.95, 0.55, 28.92, 7.47),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.6245, 1.563e-06, -4.654e-08, 3.006e-10, -1.062e-12, 1.378e-15),
}  # fmt: skip


def rows(d7, d9, d11, d16):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (46.383, 1.65, 1.705),  # 1
        (19.914, 0.05, 1.526),
        (17.00102, 12.21, None),
        (-46.696, 1.5, 1.605),
        (59.0, 3.15, None),  # 5
        (-117.243, 2.63, 1.839),
        (-64.042, d7, None),
        (69.656, 3.95, 1.839),
        (-223.405, d9, None),
        (37.955, 3.86, 1.776),  # 10
        (6991.75, d11, None),
        (-21.065, 1.25, 1.854),
        (39.72, 8.95, 1.489),
        (-22.356, 0.2, None),
        (339.726, 4.07, 1.661),  # 15
        (-42.429, d16, None),
        (42.559, 4.61, 1.727),
        (-201.557, 5.0, None),
        (INF, 29.2, 1.518),
        (INF, 4.542154, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6816320B2/example-2")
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
print(json.dumps(out))

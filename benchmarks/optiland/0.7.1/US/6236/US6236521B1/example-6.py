"""Digital still camera lens, 5 elements, 0.9404 to 1 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.047  # no value depends on it

POSITIONS = {  # d2, d12
    1: (1.3, 0.4931982),
    2: (1.53, 0.492469),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.0329786, -0.0981517, 0.0458637, 0.0),
    9: (0.0, -0.0758203, -0.0194961, 0.0380518, -0.0274684),
}  # fmt: skip


def rows(d2, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (3.492, 0.15, 1.772499),  # 1
        (1.069, d2, None),
        (1.027, 0.43, 1.743997),
        (24.503, 0.09, None),
        (INF, 0.54, None),  # 5
        (-0.582, 0.11, 1.84666),
        (2.694, 0.54, 1.6779),
        (-0.85, 0.04, None),
        (1.494, 0.39, 1.772499),
        (-8.547, 0.22, None),  # 10
        (INF, 0.74, 1.51633),
        (INF, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6236521B1/example-6")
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

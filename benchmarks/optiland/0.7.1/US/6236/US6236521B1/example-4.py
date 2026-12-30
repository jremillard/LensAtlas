"""Digital still camera lens, 5 elements, 0.97147 to 1 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.049  # no value depends on it

POSITIONS = {  # d2, d12
    1: (1.3, 0.2247235),
    2: (1.41, 0.226565),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -0.0374809, -0.299963, 0.0),
    10: (0.0, 0.140788, -0.0366529, 0.0189036),
}  # fmt: skip


def rows(d2, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (5.506, 0.18, 1.772499),  # 1
        (0.975, d2, None),
        (1.059, 0.45, 1.6779),
        (-2.511, 0.2, None),
        (INF, 0.55, None),  # 5
        (-0.574, 0.18, 1.84666),
        (6.627, 0.65, 1.696797),
        (-1.025, 0.05, None),
        (1.928, 0.5, 1.6779),
        (-2.424, 0.13, None),  # 10
        (INF, 0.85, 1.51633),
        (INF, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6236521B1/example-4")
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

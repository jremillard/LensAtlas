"""Digital still camera lens, 5 elements, 0.94436 to 1 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.047  # no value depends on it

POSITIONS = {  # d2, d12
    1: (1.08, 0.402906),
    2: (1.27, 0.4024899),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -0.10554, 0.0162936, -0.0241597, -0.0156026),
}  # fmt: skip


def rows(d2, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (4.006, 0.14, 1.772499),  # 1
        (1.018, d2, None),
        (INF, 0.1, None),
        (1.027, 0.4, 1.743997),
        (-4.383, 0.62, None),  # 5
        (-0.499, 0.1, 1.84666),
        (8.829, 0.5, 1.6779),
        (-0.799, 0.04, None),
        (2.287, 0.36, 1.772499),
        (-2.601, 0.2, None),  # 10
        (INF, 0.68, 1.51633),
        (INF, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6236521B1/example-2")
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

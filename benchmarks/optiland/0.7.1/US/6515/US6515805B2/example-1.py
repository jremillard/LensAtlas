"""Zoom lens, 4 elements, 2 to 3.7 mm, f/3.09 to 4.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.098  # no value depends on it

POSITIONS = {  # d2, d6, d8
    1: (3.703, 0.4, 0.320686),
    2: (1.996, 0.947, 0.3239379),
    3: (1.114, 1.505, 0.3044917),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0085773, -0.0021267, 0.00029253, -2.4603e-05),
    2: (0.0, 0.00041716, 0.0038291, -0.0026764, 0.0),
    3: (0.0, -0.0063784, -0.0014167, -0.0042493, 0.003198),
    5: (0.0, 0.030068, 0.32197, -0.84844, 0.71957),
}  # fmt: skip


def rows(d2, d6, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (-169.079, 0.924, 1.522),  # 1
        (2.2, d2, None),
        (2.074, 1.6, 1.8042),
        (7.532, 1.45, 1.58463),
        (-10.154, 0.2, None),  # 5
        (INF, d6, None),
        (INF, 1.7, 1.5168),
        (INF, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6515805B2/example-1")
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

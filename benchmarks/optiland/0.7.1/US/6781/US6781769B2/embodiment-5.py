"""Zoom lens, 5 elements, 28.84 to 69.84 mm, f/4.7 to 11.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d7, d11
    1: (2.34, 9.88, 6.68977),
    2: (3.0, 3.78, 28.627435),
    3: (2.4, 2.0, 44.154805),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.00019843, 8.953e-07, -1.6704e-09, -1.5727e-11),
    2: (0.0, -0.0001385, -2.2978e-07, 4.8086e-09, 4.6132e-12),
    3: (10.69, -0.0001882, -7.2487e-06, 9.6896e-08, -3.5102e-10),
    4: (0.0, 7.0678e-06, -3.1958e-06, 9.1962e-08, 1.3813e-09),
    8: (0.0, 0.00012288, 1.5069e-06, -4.4586e-08, 4.7281e-10),
    9: (0.0, 7.4324e-06, 2.0529e-06, -5.4475e-08, 3.7668e-10),
}  # fmt: skip


def rows(d2, d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-30.0, 2.0, 1.52542),  # 1
        (-26.201, d2, None),
        (-26.692, 2.0, 1.58423),
        (-50.505, 1.32, None),
        (-392.797, 3.28, 1.48749),  # 5
        (-9.12, 1.0, None),
        (INF, d7, None),
        (-45.826, 2.53, 1.58423),
        (-28.055, 4.15, None),
        (-9.18, 1.5, 1.72916),  # 10
        (-45.984, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6781769B2/embodiment-5")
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

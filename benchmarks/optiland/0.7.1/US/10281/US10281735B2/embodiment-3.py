"""Camera lens, 11 elements, 24.55 mm, f/1.45. Optiland 0.7.1.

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

POSITIONS = {  # d6, d13, d21
    1: (3.69, 3.0, 38.01),
    2: (1.06, 1.45, 42.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -7.07218e-06, -1.52849e-08, 1.49643e-11, -7.71857e-14),
    20: (0.0, -1.18658e-05, -2.84003e-09, -1.17097e-11, -7.45942e-15),
}  # fmt: skip


def rows(d6, d13, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (60.645, 2.99, 1.83481),  # 1
        (27.012, 8.0, None),
        (117.341, 3.0, 1.58313),
        (23.272, 5.95, None),
        (45.007, 5.97, 1.883),  # 5
        (-181.809, d6, None),
        (37.305, 4.8, 1.83481),
        (-220.69, 1.9, 1.497),
        (18.219, 5.66, None),
        (-50.884, 1.4, 1.65412),  # 10
        (108.422, 0.15, None),
        (27.172, 7.64, 1.497),
        (-35.855, d13, None),
        (INF, 7.09, None),
        (-17.372, 3.73, 1.804),  # 15
        (-15.383, 2.15, 1.80518),
        (-54.381, 0.25, None),
        (77.012, 8.89, 1.5924),
        (-29.139, 0.25, None),
        (-146.547, 4.6, 1.804),  # 20
        (-37.218, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10281735B2/embodiment-3")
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

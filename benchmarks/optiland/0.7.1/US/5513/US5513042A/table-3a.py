"""Camera lens with room for a converter, 29.9 mm f/3.6, f/3.6. Optiland 0.7.1.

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

POSITIONS = {  # d9
    1: (15.6979,),
    2: (18.83731,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-0.04241, -1.003e-05, -1.469e-05, 6.892e-07, -2.017e-08),
}  # fmt: skip


def rows(d9):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (9.584, 1.431, 1.88066),  # 1
        (15.326, 0.98, None),
        (-25.645, 2.448, 1.847),
        (30.168, 0.776, None),
        (23.579, 1.307, 1.88299),  # 5
        (-26.046, 0.5, None),
        (INF, 6.834, None),
        (-6.098, 2.0, 1.49154),
        (-8.962, d9, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5513042A/table-3a")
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

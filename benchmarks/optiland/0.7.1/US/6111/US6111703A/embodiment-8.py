"""Camera lens, 5 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.212, -6.94341e-07, 3.69326e-10, -4.49219e-12, 6.73436e-15),
    10: (-0.093, 1.83486e-06, 1.40753e-09, -4.9295e-13, 1.53272e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (38.146, 8.0, 1.72916),  # 1
    (64.509, 4.54, None),
    (-178.545, 3.13, 1.6398),
    (66.155, 3.9, None),
    (INF, 2.45, None),  # 5
    (70.521, 6.71, 1.60562),
    (26.82, 17.0, 1.741),
    (-108.095, 17.98, None),
    (-26.143, 5.98, 1.52542),
    (-45.155, 48.962916, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6111703A/embodiment-8")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))

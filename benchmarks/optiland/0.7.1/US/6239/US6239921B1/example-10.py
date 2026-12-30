"""Camera lens, 5 elements, 4.75 mm, f/2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.0018968, -0.00017409, 5.8303e-06),
    2: (0.0, -0.0014087, -0.00026121, -4.6363e-05),
    9: (0.0, 4.17e-05, 6.5832e-05, 1.0742e-06),
    10: (0.0, 0.0025448, 6.8837e-05, 4.466e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-16.409, 1.0, 1.5251),  # 1
    (3.09, 3.427, None),
    (11.537, 1.826, 1.85),
    (-13.947, 2.799, None),
    (INF, 1.2, None),  # 5
    (14.134, 2.638, 1.7725),
    (-4.734, 0.75, 1.75),
    (14.443, 2.331, None),
    (6.298, 2.374, 1.5251),
    (-12.035, 0.5, None),  # 10
    (INF, 3.4, 1.5168),
    (INF, 2.255379, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6239921B1/example-10")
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

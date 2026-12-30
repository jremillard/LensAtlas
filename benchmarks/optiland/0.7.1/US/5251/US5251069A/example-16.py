"""Small lens for an image sensor, 2 elements, 1.8 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.09  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0324, 0.013425, -0.000570018, 1.95283e-05),
    2: (0.1532, -0.0265704, 0.0070037, -0.0009184),
    3: (-0.8823, -0.00121141, 0.00196613, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-5.168, 1.0, 1.5451),  # 1
    (2.028, 4.087, None),
    (1.987, 4.488, 1.5451),
    (-4.271, 0.5, None),
    (INF, 0.7, 1.51633),  # 5
    (INF, 2.0688, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5251069A/example-16")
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

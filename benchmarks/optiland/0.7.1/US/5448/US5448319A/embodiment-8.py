"""Camera lens, 3 elements, 7 mm, f/8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.35  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00099376, 1.1082e-05, -1.01e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (18.6732, 1.0, 1.48749),  # 1
    (3.7831, 9.5367, None),
    (INF, 0.7164, None),
    (5.0314, 2.4019, 1.84666),
    (2.7656, 3.6106, 1.48749),  # 5
    (-6.4383, 7.1787, None),
    (INF, 4.53, 1.54771),
    (INF, 0.8, 1.5242),
    (INF, 1.000524, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5448319A/embodiment-8")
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

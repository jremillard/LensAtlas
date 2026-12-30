"""Date printing lens of a camera, 2 elements, 0.7x. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.46  # no value depends on it
DISTANCE = 14.026  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    3: (-1.5, -0.0004955, -0.00016538, 0.00010243),
    5: (-1.5, 0.00035973, 0.000678, -0.00046321),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.2, None),  # 1
    (6.28, 9.7, 1.48993),
    (-4.236, 2.8, None),
    (-4.615, 3.2, 1.48993),
    (-5.123, 5.074255, None),  # 5
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5721994A/embodiment-4-second-mode")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
print(json.dumps(out))

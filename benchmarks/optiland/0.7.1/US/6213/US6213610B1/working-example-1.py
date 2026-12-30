"""Four-mirror projection system for extreme ultraviolet light, NA 0.1, 1/4x, ring radius 30 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it
DISTANCE = 430.079395  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -8.80464e-10, 5.71681e-15, -6.49958e-20, 4.58803e-25),
    3: (0.0, -4.70138e-11, -8.17504e-17, -2.03736e-23, -6.78385e-28),
    5: (0.0, 8.32308e-09, 1.03672e-13, -1.7593e-17, 7.00374e-21),
    6: (0.0, 1.62223e-11, 6.92754e-17, -6.22518e-22, 1.93427e-26),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 328.252083, None),  # 1
    (INF, -567.459189, "mirror"),
    (1042.96191, 871.304731, "mirror"),
    (INF, 293.356081, None),
    (409.29671, -547.201623, "mirror"),  # 5
    (655.87223, 642.640534, "mirror"),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6213610B1/working-example-1")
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
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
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
out["magnification"] = magnification(lens)
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))

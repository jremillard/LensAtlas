"""Four-mirror projection system for extreme ultraviolet light, NA 0.1, 1/4x, stop at mirror M3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it
DISTANCE = 1217.6324  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -5.8979e-11, -7.6601e-16, 2.2465e-20, -3.0192e-25),
    2: (-1.157332, 0.0, -1.3838e-16, 2.6899e-21, -5.5472e-26),
    4: (0.116, 0.0, 2.69e-16, -1.7417e-20, 6.5082e-25),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (7209.8, -687.87712, "mirror"),  # 1
    (1254.0, 511.9303, "mirror"),
    (396.47273, -266.70187, "mirror"),
    (536.32695, 493.652606, "mirror"),  # 4
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6014252A/table-6")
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

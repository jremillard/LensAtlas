"""Wide projection television lens with 3 lenses, 92.1 mm F/1.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.525  # um
STOP = 2  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 750.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.0, 3.789e-07, 1.225e-10, -4.456e-14, 1.298e-17),
    5: (-1.0, -4.84e-07, 1.411e-10, -5.227e-14, 5.667e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (512.8, 5.0, 1.5727),  # 1
    (493.1, 25.63, None),
    (164.6, 21.0, 1.5727),
    (-136.9, 36.28, None),
    (482.0, 25.0, 1.5727),  # 5
    (-104.6, 52.28, None),
    (-119.2, 12.0, 1.52),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4699477A/table-1")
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
out["magnification"] = magnification(lens)
out["f_picture"] = None  # this program cannot calculate it
print(json.dumps(out))

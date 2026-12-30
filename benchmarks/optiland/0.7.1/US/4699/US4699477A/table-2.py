"""Wide projection television lens with 3 lenses, 92.3 mm F/1.2. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.0, 5.435e-07, 8.08e-11, -3.581e-15),
    5: (-1.0, -3.609e-07, 2.297e-11, -6.778e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 5.0, 1.5727),  # 1
    (INF, 23.8, None),
    (215.6, 19.0, 1.5727),
    (-108.3, 42.97, None),
    (851.3, 23.0, 1.5727),  # 5
    (-97.2, 48.97, None),
    (-119.1, 12.0, 1.52),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4699477A/table-2")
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

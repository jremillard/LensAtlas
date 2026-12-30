"""Wide projection television lens with 4 lenses, 78.4 mm F/1.05. Optiland 0.7.1.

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
DISTANCE = 800.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 6.416e-07, -1.043e-11, 1.096e-13, -1.379e-17),
    5: (0.0, -1.086e-06, 1.292e-10, -1.605e-13, 2.513e-17),
    7: (-0.2597, 0.0, 1.022e-09, -4.085e-13, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (98.1, 5.0, 1.5727),  # 1
    (131.7, 29.88, None),
    (83.7, 25.0, 1.5727),
    (-141.3, 24.64, None),
    (-400.4, 15.0, 1.5727),  # 5
    (-91.4, 30.81, None),
    (-42.5, 5.0, 1.5727),
    (INF, 3.0, 1.41),
    (INF, 8.0, 1.52),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4699476A/table-3")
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

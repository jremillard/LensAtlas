"""Wide projection television lens with a cooled tube, F/0.91, table 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 1.0  # no value depends on it
DISTANCE = 819.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.9294, -1.0254e-06, -3.8279e-10, -6.1606e-13, 1.3589e-16),
    2: (-16710.2, -8.47e-07, -7.2228e-10, -2.0155e-14, 1.674e-17),
    3: (0.6876, -8.2913e-07, 2.1159e-09, -1.8364e-12, 7.3846e-16),
    4: (-7.887, -3.8067e-07, 1.2746e-10, -5.84e-14, 1.6748e-16),
    5: (-0.1521, -4.8868e-06, -2.875e-09, 2.3051e-12, -1.6748e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (70.8929, 14.764, 1.4936),  # 1
    (1344.7, 25.089, None),
    (73.128, 22.5, 1.4936),
    (-95.217, 29.876, None),
    (-52.509, 1.97, 1.4936),  # 5
    (INF, 3.0, 1.41),
    (INF, 5.0, 1.5403),
    (INF, 5.0, 1.41),
    (INF, 12.5, 1.5403),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4810075A/table-5")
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
print(json.dumps(out))

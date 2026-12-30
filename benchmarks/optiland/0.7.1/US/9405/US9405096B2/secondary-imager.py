"""Small auxiliary camera lens with three elements, 0.75 mm F/3.3, secondary imager. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.6  # um
STOP = 2
EPD = 0.038  # no value depends on it
DISTANCE = 500.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -8.2149538, 357.50983, -16774.664, 368592.59, -3038141.5),
    4: (0.0, -20.095362, 292.3116, -2265.8684, 9377.0861, -13967.822),
    5: (0.0, -15.043092, 155.53925, -493.80101, 610.8048, 0.0),
    6: (0.0, 2.4006246, -33.994105, 119.61178, -133.14971, 0.0),
    7: (0.0, 1.0814679, -8.958408, 25.738143, -43.208755, 16.62109),
    8: (0.0, 0.64830739, 24.821305, -102.1503, 156.58618, -85.760241),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.1, None),  # 1
    (INF, 0.09, None),
    (3.886472, 0.509, 1.534418),
    (-0.5782696, 0.06487581, None),
    (-0.5383768, 0.303, 1.636259),  # 5
    (-1.698374, 0.05130877, None),
    (0.713348, 0.565, 1.534418),
    (-0.7618981, 0.04783424, None),
    (INF, 0.3, 1.516296),
    (INF, 0.15, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9405096B2/secondary-imager")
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
out["f"] = None  # this program cannot calculate it
print(json.dumps(out))

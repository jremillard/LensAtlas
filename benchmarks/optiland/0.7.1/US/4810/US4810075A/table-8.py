"""Wide projection television lens with a cooled tube, F/0.91, table 8. Optiland 0.7.1.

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
    1: (-1.701, -2.4403e-06, -6.063e-10, -7.8491e-13, 4.0809e-16),
    2: (-100.0, -2.2023e-06, -6.9173e-10, 2.8007e-14, 1.3547e-16),
    5: (-50.0, 2.0043e-06, -1.2602e-10, -4.6516e-13, 4.4626e-16),
    6: (-3.639, 1.1479e-07, 2.4464e-10, -3.6737e-13, 3.0834e-16),
    7: (-0.06641, -6.54e-06, -4.3317e-11, -1.4878e-12, -5.5273e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (89.996, 12.822, 1.4936),  # 1
    (625.255, 19.4141, None),
    (91.737, 9.0, 1.51827),
    (340.758, 1.5, None),
    (125.409, 14.5, 1.4936),  # 5
    (-101.808, 36.53, None),
    (-60.915, 1.97, 1.4936),
    (INF, 3.0, 1.41),
    (INF, 5.0, 1.5403),
    (INF, 5.0, 1.41),  # 10
    (INF, 12.5, 1.5403),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4810075A/table-8")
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

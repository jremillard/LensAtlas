"""Wide projection television lens with a cooled tube, F/0.91, table 10. Optiland 0.7.1.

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
    1: (-1.701, -1.481e-06, -3.326e-10, -7.6072e-13, 2.4036e-16),
    2: (-100.0, -1.484e-06, -6.013e-10, -7.1801e-14, 8.011e-17),
    5: (-39.1825, 1.4414e-06, 1.9887e-10, -1.7072e-13, 2.7198e-16),
    6: (-5.7556, -1.4915e-07, 5.4784e-10, -2.882e-13, 2.0724e-16),
    7: (-0.2047, -5.8814e-06, -8.5215e-10, -7.0166e-13, -3.1001e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (75.303, 15.443, 1.4936),  # 1
    (649.802, 19.9291, None),
    (87.166, 9.0, 1.51827),
    (286.017, 2.5, None),
    (133.85, 14.5, 1.4936),  # 5
    (-109.235, 31.61, None),
    (-57.512, 1.97, 1.4936),
    (INF, 3.0, 1.41),
    (INF, 5.0, 1.5403),
    (INF, 5.0, 1.41),  # 10
    (INF, 12.5, 1.5403),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4810075A/table-10")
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

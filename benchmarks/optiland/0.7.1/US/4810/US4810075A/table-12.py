"""Wide projection television lens with a cooled tube, F/0.91, table 12. Optiland 0.7.1.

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
    1: (-1.701, -1.6765e-06, -3.8848e-10, -7.7833e-13, 2.737e-16),
    2: (-100.0, -1.534e-06, -5.8971e-10, -6.6846e-14, 7.7986e-17),
    3: (0.0, 2.3104e-07, -1.8291e-10, -1.0619e-13, -8.2655e-18),
    4: (0.0, 1.2941e-08, 1.3888e-10, 7.4729e-14, 6.2246e-17),
    5: (-43.768, 1.4358e-06, 2.4884e-10, -4.9221e-14, 3.2732e-16),
    6: (-5.78, -2.8575e-07, 2.4323e-10, -4.0107e-13, 2.953e-16),
    7: (0.3325, -6.071e-06, -1.4308e-09, 6.5297e-13, -1.418e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (80.323, 14.586, 1.4936),  # 1
    (1240.295, 21.4751, None),
    (87.305, 9.0, 1.51827),
    (296.647, 0.5, None),
    (133.784, 14.5, 1.4936),  # 5
    (-103.66, 32.784, None),
    (-54.849, 1.97, 1.4936),
    (INF, 3.0, 1.41),
    (INF, 5.0, 1.5403),
    (INF, 5.0, 1.41),  # 10
    (INF, 12.5, 1.5403),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4810075A/table-12")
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

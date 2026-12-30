"""Wide projection television lens with a cooled tube, F/0.91, table 11. Optiland 0.7.1.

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
    1: (-1.701, -2.4577e-06, -6.9851e-10, -8.1041e-13, 4.3027e-16),
    2: (-100.0, -2.2519e-06, -7.6515e-10, 1.2566e-14, 1.5082e-16),
    5: (-50.0, 1.8588e-06, -1.2544e-10, -4.3664e-13, 4.1362e-16),
    6: (-3.639, 2.4502e-08, 2.8046e-10, -3.6344e-13, 2.8625e-16),
    7: (-0.09955, -6.5347e-06, 1.8582e-10, -1.7284e-12, 8.5182e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (87.637, 12.39, 1.4936),  # 1
    (435.438, 18.6481, None),
    (88.969, 9.0, 1.51827),
    (330.814, 2.5, None),
    (124.525, 14.5, 1.4936),  # 5
    (-101.82, 36.5, None),
    (-61.55, 1.97, 1.4936),
    (INF, 3.0, 1.41),
    (INF, 5.0, 1.5403),
    (INF, 5.0, 1.41),  # 10
    (INF, 12.5, 1.5403),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4810075A/table-11")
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

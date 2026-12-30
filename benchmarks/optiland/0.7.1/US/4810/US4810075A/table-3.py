"""Wide projection television lens with a cooled tube, F/0.91, table 3. Optiland 0.7.1.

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
    1: (-2.14273, -1.0977e-06, -4.2791e-10, -6.2481e-13, 1.3913e-16),
    2: (-2231.044, -8.9896e-07, -7.5804e-10, -2.8993e-14, 1.7578e-17),
    3: (0.5655, -9.2461e-07, 2.1186e-09, -1.8462e-12, 7.0346e-16),
    4: (-8.4915, -4.016e-07, 6.2255e-11, -9.5483e-14, 1.7222e-16),
    5: (-0.19658, -4.7511e-06, -3.0027e-09, 2.268e-12, -1.3932e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (72.0293, 13.764, 1.4936),  # 1
    (787.6048, 25.7404, None),
    (71.6792, 22.5, 1.4936),
    (-94.2325, 31.38, None),
    (-52.9143, 1.97, 1.4936),  # 5
    (INF, 3.0, 1.41),
    (INF, 5.0, 1.5403),
    (INF, 5.0, 1.41),
    (INF, 12.5, 1.5403),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4810075A/table-3")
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

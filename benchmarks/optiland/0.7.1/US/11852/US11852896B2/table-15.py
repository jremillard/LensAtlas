"""Telephoto lens, 7 elements, 19.05 mm, f/3.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.95  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (-1.08842, 0.0005, -1e-05, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, 0.00264, -0.00119, 0.00026, -3e-05, 0.0, 0.0),
    6: (0.0, 0.00026, -0.00257, 0.00076, -0.00013, 2e-05, 0.0),
    7: (0.0, -0.00299, -0.00389, 0.00188, -0.00044, 6e-05, 0.0),
    8: (0.0, -0.00569, -0.00486, 0.00299, -0.00074, 0.0001, -1e-05),
    9: (0.0, -0.00346, -0.00135, -0.00082, 0.00076, -0.00022, 3e-05),
    10: (0.0, -0.00307, 0.01074, -0.00701, 0.00235, -0.00044, 5e-05),
    11: (0.0, -0.0179, 0.01333, -0.00364, 0.00034, 5e-05, -2e-05),
    12: (0.0, -0.00107, 0.00207, 0.00163, -0.00109, 0.00026, -3e-05),
    13: (0.0, 0.01296, -0.0044, 0.00247, -0.00089, 0.00019, -3e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 5.5, 1.723),  # 1
    (INF, 5.5, 1.723),
    (INF, 3.0, None),
    (5.76, 2.842, 1.537),
    (-11.62, 0.47, None),  # 5
    (24.95, 0.783, 1.621),
    (4.03, 0.706, None),
    (87.9, 1.347, 1.679),
    (76.43, 0.167, None),
    (-7.28, 0.681, 1.642),  # 10
    (-5.88, 0.1, None),
    (-4.17, 0.55, 1.571),
    (-4.46, 1.02, None),
    (INF, 0.11, 1.519),
    (INF, 10.777, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11852896B2/table-15")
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


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))

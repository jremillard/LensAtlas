"""Projection lens for a television tube, 133.8 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 2816.1  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 8.2623e-08, -5.178e-12, 1.733e-15, 3.7008e-20),
    3: (0.0, -3.8011e-07, -1.2848e-11, -2.934e-14, 3.5475e-18),
    7: (0.0, 1.2836e-08, -1.9602e-11, -4.313e-15, 1.4965e-18),
    11: (0.0, 3.8203e-08, -1.2903e-11, 7.2437e-15, -1.6859e-18),
    12: (0.0, 2.0996e-08, 9.1967e-12, 1.0826e-14, 5.7428e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (115.356, 21.43, 1.49037),  # 1
    (400.932, 10.89, None),
    (93.672, 6.0, 1.49037),
    (90.576, 22.09, None),
    (-13689.826, 4.0, 1.58557),  # 5
    (78.121, 26.61, 1.49037),
    (455.269, 1.0, None),
    (117.5, 31.98, 1.58913),
    (-155.635, 28.82, None),
    (-480.479, 10.0, 1.48928),  # 10
    (-145.335, 31.5, None),
    (-57.948, 5.0, 1.48874),
    (-65.0, 15.0, 1.4366),
    (INF, 14.1, 1.55206),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5237456A/embodiment-2")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
out["magnification"] = magnification(lens)
print(json.dumps(out))

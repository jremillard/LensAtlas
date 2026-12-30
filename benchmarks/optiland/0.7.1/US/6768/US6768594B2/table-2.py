"""Projection television lens, 81.34 mm, F/0.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 865.086  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0636, -1.09e-06, -2.19e-09, 1.26e-12, -2.83e-16, 2.45e-20),
    2: (0.9268, -2.52e-08, -2e-09, 2.42e-12, -1.02e-15, 1.67e-19),
    3: (-0.2952, 2.11e-06, 2.99e-10, 5.58e-13, -5.14e-16, 1.08e-19),
    4: (18.2411, 1.4e-06, -2.73e-10, 2.37e-13, -1.68e-16, 3.96e-20),
    7: (-80540.0, -1.16e-06, 5.98e-10, -9.74e-13, 1.11e-15, -3.8e-19),
    8: (1.5439, 1.71e-07, 1.03e-09, -1.44e-12, 1.73e-15, -5.47e-19),
    9: (0.0805, -8.4e-07, -7.53e-10, 2.16e-12, -1.54e-15, 4.08e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (78.379, 7.35, 1.4924),  # 1
    (167.881, 13.891, None),
    (-292.697, 10.0, 1.4924),
    (-229.024, 1.651, None),
    (71.598, 22.0, 1.59137),  # 5
    (-883.919, 14.128, None),
    (10000.0, 10.0, 1.4924),
    (-119.682, 24.695, None),
    (-45.286, 4.5, 1.4924),
    (-50.132, 12.8, 1.44703),  # 10
    (INF, 14.1, 1.56232),
    (-350.0, 0.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6768594B2/table-2")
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


out = {}
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))

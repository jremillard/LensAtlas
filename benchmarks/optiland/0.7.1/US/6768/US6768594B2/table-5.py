"""Projection television lens, 67.24 mm, F/0.84. Optiland 0.7.1.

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
DISTANCE = 869.251  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.1487, -1.2e-06, -2.22e-09, 1.22e-12, -3e-16, 3.21e-20),
    2: (10.4184, 1.83e-07, -1.99e-09, 2.35e-12, -1.07e-15, 1.7e-19),
    3: (-398.4178, 1.93e-06, 2.98e-10, 5.43e-13, -5.19e-16, 1.22e-19),
    4: (24.4865, 8.56e-07, -3e-10, 3.28e-13, -1.24e-16, 3e-20),
    7: (-13950000000.0, -1.07e-06, 4.79e-10, -9.34e-13, 5.9e-16, -1.9e-19),
    8: (4.5591, -3.45e-07, 1.29e-09, -1.95e-12, 1.54e-15, -4.53e-19),
    9: (-0.1864, -5.37e-07, -6.54e-10, 2.97e-12, -2.62e-15, -4.53e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (83.391, 7.35, 1.4924),  # 1
    (199.357, 12.799, None),
    (-1322.507, 10.0, 1.4924),
    (-301.112, 0.38, None),
    (93.952, 22.0, 1.59137),  # 5
    (-171.334, 19.376, None),
    (133.901, 10.0, 1.4924),
    (-128.965, 17.64, None),
    (-37.553, 4.5, 1.4924),
    (-50.132, 12.6, 1.44703),  # 10
    (INF, 14.1, 1.56232),
    (-350.0, 0.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6768594B2/table-5")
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

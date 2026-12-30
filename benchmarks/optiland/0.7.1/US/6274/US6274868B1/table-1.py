"""Infrared scanning camera optics of an aircraft turret, behind the scan mirror, f = 50 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -8.34939e-07, 1.88135e-09, -4.11252e-12, 3.33013e-15),
    3: (0.0, -1.63317e-06, -2.69587e-09, 1.1111e-11, -3.21994e-14),
    5: (0.0, -4.5752e-06, 2.38032e-09, -6.5616e-12, 5.07377e-15),
    7: (0.0, 2.13285e-05, 4.71215e-09, 8.89595e-11, -5.00957e-13),
    10: (0.0, 1.19285e-05, -1.12596e-08, 1.91841e-10, -1.16197e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (70.1751, 8.1077, 3.2778),  # 1
    (183.4726, 7.6886, None),
    (41.5221, 11.7856, 3.2778),
    (26.5557, 59.7535, None),
    (-56.913, 13.0404, 3.2778),  # 5
    (-37.9959, 45.4762, None),
    (51.3128, 2.3597, 2.2002),
    (19.1694, 1.9533, None),
    (23.683, 3.3579, 3.2778),
    (74.7067, 4.9454, None),  # 10
    (INF, 1.016, 4.0031),
    (INF, 0.0, None),
    (INF, 12.4841, None),
    (INF, 0.508, 4.0031),
    (INF, 9.8552, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6274868B1/table-1")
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
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))

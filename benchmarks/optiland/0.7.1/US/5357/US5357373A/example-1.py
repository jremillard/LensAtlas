"""Projection lens for a television tube, 73.2 mm, F/1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 648.748  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.39128e-06, -7.04233e-10, -2.34039e-13, 1.54546e-16),
    2: (0.0, -9.75282e-07, -7.28753e-10, 1.3477e-12, -4.32777e-16),
    3: (0.0, 9.76069e-06, -4.95042e-09, 2.22734e-12, -5.94013e-16),
    4: (0.0, 1.00671e-05, -5.51495e-09, 1.30134e-12, -1.38681e-16),
    7: (0.0, -1.19785e-06, 9.3358e-10, -1.864e-12, 9.10699e-16),
    8: (0.0, -2.92322e-07, 8.13352e-10, -1.54755e-12, 8.40542e-16),
    9: (0.0, -2.15669e-06, 2.82314e-10, 6.99156e-13, -4.02743e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (65.0935, 7.643, 1.49193),  # 1
    (180.4744, 10.102, None),
    (-53.8844, 3.5, 1.49193),
    (-74.8391, 4.866, None),
    (72.816, 21.5, 1.5168),  # 5
    (-120.5622, 15.62, None),
    (-403.5096, 7.8, 1.49133),
    (-87.0411, 29.001, None),
    (-41.9562, 3.2, 1.4908),
    (-45.0, 8.0, 1.43828),  # 10
    (INF, 14.1, 1.55206),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5357373A/example-1")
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))

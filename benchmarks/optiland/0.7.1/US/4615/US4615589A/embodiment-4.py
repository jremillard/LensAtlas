"""Projection lens for a television tube, F/0.91, 42 degrees. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -2.62514e-07, 1.65749e-11, -1.15022e-14, 2.08546e-19),
    2: (0.0, 6.31935e-08, 1.66052e-11, -8.53085e-15, 1.84499e-18),
    5: (0.0, -2.37721e-06, 2.71072e-09, -7.82137e-13, 2.23478e-16),
    6: (0.0, -1.24575e-06, 5.99609e-10, -1.7152e-13, 4.68038e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (81.65, 25.86, 1.493),  # 1
    (-1725.11, 71.74, None),
    (91.89, 20.74, 1.591),
    (-173.96, 28.79, None),
    (-48.98, 5.29, 1.493),  # 5
    (230.42, 12.84, None),
    (INF, 8.26, 1.507),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4615589A/embodiment-4")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))

"""Projection lens for a television tube, F/0.91, 43 degrees. Optiland 0.7.1.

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
    1: (0.0, -2.51429e-07, -8.97065e-12, -1.42747e-14, -2.71508e-19),
    2: (0.0, 6.86612e-08, -8.13073e-12, -1.18013e-14, 2.05984e-18),
    5: (0.0, -2.11463e-06, 2.43354e-09, -8.61289e-13, 3.11704e-16),
    6: (0.0, -1.15615e-06, 6.71993e-10, -2.18493e-13, 3.73693e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (81.85, 26.38, 1.493),  # 1
    (5924.7, 66.29, None),
    (95.48, 21.1, 1.591),
    (-179.41, 33.82, None),
    (-47.36, 5.28, 1.493),  # 5
    (426.78, 13.1, None),
    (INF, 8.24, 1.507),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4615589A/embodiment-2")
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

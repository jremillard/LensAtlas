"""Compact projection television lens of three lenses, 107.272 mm F/1.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.177684, -1.46766e-07, 5.59345e-12, 4.48889e-15, -2.63074e-18),
    2: (0.0, 1.26654e-07, 6.97637e-11, -1.88187e-14, 1.72086e-18),
    5: (-0.298233, -1.11187e-06, 1.74088e-09, -1.1104e-12, 4.17534e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (67.279, 24.75, 1.49383),  # 1
    (933.523, 53.34, None),
    (121.118, 13.86, 1.66152),
    (-549.439, 35.18, None),
    (-41.337, 4.0, 1.49383),  # 5
    (INF, 15.0, 1.4),
    (INF, 11.3, 1.50701),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4690515A/embodiment-7")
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

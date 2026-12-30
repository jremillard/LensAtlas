"""Compact projection television lens of three lenses, 107.092 mm F/1.07. Optiland 0.7.1.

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
    1: (-0.185703, -1.58529e-07, 1.02218e-11, 7.83141e-15, -2.42171e-18),
    2: (0.0, 1.13389e-07, 9.51142e-11, -1.67223e-14, 1.3225e-18),
    5: (-0.27748, 2.29358e-07, 5.6626e-10, -6.11644e-13, 3.78696e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (68.108, 24.75, 1.49383),  # 1
    (534.862, 50.32, None),
    (129.497, 13.86, 1.66152),
    (-341.603, 39.92, None),
    (-40.519, 4.0, 1.49383),  # 5
    (INF, 15.0, 1.4),
    (INF, 11.3, 1.50701),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4690515A/embodiment-6")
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

"""Two-lens disc objective, NA 0.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.65  # um
STOP = 1  # not given in the patent
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.515678, 0.00159585, 0.000119665, 2.503e-05, 3.25711e-07),
    2: (2.998099, 0.0105826, -0.00236471, 0.000426412, -3.6653e-05),
    3: (-0.32804, 0.00883551, 0.00313709, -0.000616805, 0.000587869),
    4: (10.0, 0.0306812, -0.0468888, 0.001, 0.0001),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.01222, 2.15, 1.586422),  # 1
    (7.36849, 0.0, None),
    (2.0, 1.45, 1.586422),
    (4.06432, 0.503893, None),
    (INF, 0.1, 1.581637),  # 5
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5880893A/example-1")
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

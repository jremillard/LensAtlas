"""Objective lens for optical discs with a cemented color corrector, 3.29 mm, NA 0.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.633  # um
STOP = 1  # not given in the patent
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.6, 0.0, 0.0, 0.0, 0.0),
    4: (-0.3265, -0.002263, -0.0005014, -7.162e-06, -3.194e-05),
    5: (0.0, 0.0167, -0.00508, 0.0008, -4.848e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.8, 1.73541),  # 1
    (2.28, 2.0, 1.73804),
    (INF, 5.0, None),
    (2.18, 2.25, 1.54151),
    (-6.25, 1.332, None),  # 5
    (INF, 1.2, 1.58156),
    (INF, 0.0, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5629799A/example-4b")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
out["f"] = focal_length(build(ROWS[0:5], first=1))
print(json.dumps(out))

"""Rigid endoscope with relay lenses and eyepiece, 17 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-34.9147, 0.0038319, -7.736e-05, 1.4079e-09, -8.7328e-29),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (20.46, 1.0, 1.78471),  # 1
    (2.7218, 1.2, None),
    (INF, 15.0, 1.788),
    (-7.6691, 0.2003, None),
    (24.2126, 4.5, 1.60311),  # 5
    (-5.0, 1.483, 1.84666),
    (-18.693, 5.61, None),
    (12.2983, 5.0, 1.5168),
    (INF, 13.0, 1.5168),
    (-29.0938, 43.9999, None),  # 10
    (69.2137, 4.511, 1.5168),
    (-14.3232, 2.0, 1.66446),
    (-29.8775, 25.62, None),
    (INF, 25.62, None),
    (29.875, 2.0, 1.66446),  # 15
    (14.3232, 4.511, 1.5168),
    (-69.2137, 40.95, None),
    (59.9772, 22.3, 1.5168),
    (-59.9772, 40.95, None),
    (69.2137, 4.511, 1.5168),  # 20
    (-14.3232, 2.0, 1.66446),
    (-29.8775, 51.24, None),
    (29.875, 2.0, 1.66446),
    (14.3232, 4.511, 1.5168),
    (-69.2137, 73.5603, None),  # 25
    (108.6187, 1.9869, 1.78472),
    (16.4237, 4.5, 1.66998),
    (-19.312, -995.6596, None),  # 28
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5005957A/embodiment-25")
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
out["f_objective"] = focal_length(build(ROWS[0:10], first=1))
print(json.dumps(out))

"""Telecentric projector lens with prism, 17 mm F/3, example 10. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.85  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    4: (-1.0, 1.5993e-06, -7.5948e-09, -7.4659e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (52.995, 4.4, 1.48749),  # 1
    (26.161, 12.0, None),
    (74.584, 5.6, 1.4927),
    (18.899, 48.4, None),
    (22.837, 2.0, 1.80518),  # 5
    (20.03, 3.5, None),
    (61.131, 3.9, 1.7569),
    (-113.879, 1.9, None),
    (INF, 21.1, None),
    (-269.249, 4.0, 1.497),  # 10
    (-37.244, 0.3, None),
    (-107.207, 2.4, 1.6815),
    (36.912, 2.0, None),
    (34.173, 7.8, 1.497),
    (-47.562, 0.3, None),  # 15
    (-265.161, 2.8, 1.6815),
    (31.457, 3.8, None),
    (52.182, 7.0, 1.4931),
    (-51.292, 0.3, None),
    (35.751, 7.0, 1.4931),  # 20
    (-7249.529, 6.0, None),
    (INF, 32.5, 1.5168),
    (INF, 6.82098, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6275343B1/example-10")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f_12"] = focal_length(build(ROWS[0:8], first=1))
print(json.dumps(out))

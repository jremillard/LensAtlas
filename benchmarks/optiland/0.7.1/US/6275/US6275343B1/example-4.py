"""Telecentric projector lens with prism, 14 mm F/3, example 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.7  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    4: (-1.0, -6.494e-06, -1.4838e-08, 6.5447e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (56.949, 3.5, 1.48749),  # 1
    (24.421, 12.2, None),
    (86.868, 4.5, 1.4927),
    (20.404, 36.0, None),
    (21.557, 3.0, 1.80741),  # 5
    (15.241, 2.2, None),
    (19.987, 3.5, 1.75),
    (INF, 0.5, None),
    (INF, 10.5, None),
    (-29.898, 2.2, 1.7552),  # 10
    (22.237, 9.0, 1.618),
    (-23.265, 0.3, None),
    (117.095, 2.5, 1.6815),
    (28.323, 4.3, None),
    (102.045, 6.0, 1.497),  # 15
    (-38.473, 0.3, None),
    (32.282, 8.7, 1.497),
    (-71.281, 9.0, None),
    (INF, 27.0, 1.5168),
    (INF, 0.6461171, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6275343B1/example-4")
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
out["f_12"] = focal_length(build(ROWS[0:7], first=1))
print(json.dumps(out))

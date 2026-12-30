"""Telecentric projector lens with prism, 16.7 mm F/3, example 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.84  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    4: (-1.0, -4.913e-06, -1.3094e-08, 1.2628e-13),
    5: (0.0, -4.0869e-06, 6.6663e-09, -5.3678e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (192.628, 3.1, 1.5168),  # 1
    (25.931, 8.3, None),
    (39.152, 4.4, 1.493),
    (19.182, 47.0, None),
    (53.352, 3.0, 1.80358),  # 5
    (-210.082, 0.3, None),
    (INF, 15.7, None),
    (-294.114, 2.2, 1.80518),
    (54.136, 4.5, 1.618),
    (-66.161, 2.5, None),  # 10
    (-182.469, 2.4, 1.6815),
    (33.904, 2.4, None),
    (37.908, 8.0, 1.4931),
    (-37.908, 0.3, None),
    (128.145, 2.8, 1.6815),  # 15
    (32.653, 4.9, None),
    (137.824, 5.6, 1.4931),
    (-57.246, 0.3, None),
    (43.413, 7.4, 1.4931),
    (-95.205, 10.0, None),  # 20
    (INF, 34.0, 1.5168),
    (INF, 0.4138803, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6275343B1/example-2")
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
out["f_12"] = focal_length(build(ROWS[0:6], first=1))
print(json.dumps(out))

"""Wide-field microscope eyepiece with its imaging lens, 22.906 mm, 80 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 19
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, 4.8343e-06, 3.423e-10, 5.4239e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (114.0424, 10.2571, 1.51633),  # 1
    (-76.4366, 3.5262, 1.62004),
    (-272.3704, 31.4642, None),
    (INF, 72.675, 1.56883),
    (INF, 2.05, None),  # 5
    (INF, 100.68, 1.56883),
    (INF, 1.5, None),
    (164.2153, 5.339, 1.80518),
    (-85.4978, 4.5831, 1.51633),
    (39.37, 23.0312, None),  # 10
    (INF, 11.9123, None),
    (-48.5353, 11.0187, 1.53996),
    (-28.3728, 0.5, None),
    (74.6549, 4.6647, 1.76182),
    (30.984, 16.8967, 1.60311),  # 15
    (-71.4032, 0.5, None),
    (29.0223, 10.0396, 1.7725),
    (101.1388, 17.5, None),
    (INF, 0.0, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5959782A/embodiment-2")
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
out["f_eyepiece"] = focal_length(build(ROWS[7:18], first=8))
out["f_rear"] = focal_length(build(ROWS[10:18], first=11))
print(json.dumps(out))

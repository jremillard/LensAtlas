"""Camera lens, 10 elements, 100 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -1.0442e-06, -1.6473e-10, 4.7666e-15, -5.1029e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (211.364, 10.6196, 1.58875),  # 1
    (88.6519, 52.5418, None),
    (513.1778, 18.8774, 1.58875),
    (-486.5498, 0.3622, None),
    (271.7749, 18.3096, 1.80518),  # 5
    (-2061.1302, 11.1279, 1.59551),
    (82.7968, 34.4311, None),
    (99.3778, 28.5352, 1.72),
    (-173.1764, 0.5916, None),
    (-2067.0856, 4.9348, 1.59551),  # 10
    (141.7259, 11.8978, None),
    (INF, 15.3023, None),
    (-145.5991, 8.0338, 1.504),
    (INF, 14.187, None),
    (-89.9779, 5.2039, 1.84666),  # 15
    (270.7431, 27.2056, 1.816),
    (-81.6984, 0.3544, None),
    (2024.6124, 15.5461, 1.816),
    (-152.0902, 130.725121, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US4770512A/embodiment-2")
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
out["f_I"] = focal_length(build(ROWS[0:4], first=1))
out["f_In"] = focal_length(build(ROWS[0:2], first=1))
print(json.dumps(out))

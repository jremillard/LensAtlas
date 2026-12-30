"""Camera lens, 4 elements, 4.45 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (19.0, -0.0002233114714, 0.002639754213, -0.001153737732, 0.0003511654658, 0.0, 0.0, 0.0, 0.0),
    8: (2.627027355, -0.003589776921, 0.006084069408, -0.008672323595, -0.0004158164469, 0.007032788895, -0.005350731115, 0.001688506094, -0.0002029192614),
    9: (4.018784265, 0.0009896544867, 0.0002898307826, 0.00975810419, -0.00444980697, -0.00173472051, 0.003071945302, -0.001282136406, 0.000191829344),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-13.7687, 0.9, 1.69098),  # 1
    (3.7445, 2.974, None),
    (INF, 0.201, None),
    (4.9436, 2.998, 1.883),
    (-11.5885, 1.098, None),  # 5
    (-4.1105, 0.701, 1.92286),
    (198.2276, 0.2, None),
    (5.5822, 2.0, 1.69098),
    (-6.1015, 5.688, None),
    (INF, 0.25, 1.5168),  # 10
    (INF, 0.497, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US8508862B2/example-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
radius, thickness, index = ROWS[0]
out["f_1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
print(json.dumps(out))

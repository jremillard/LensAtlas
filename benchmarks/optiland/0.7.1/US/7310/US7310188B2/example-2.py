"""Projection lens with plastic aspheres, 53 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 0.1281, -0.21719, 0.19809, -0.10039, 0.0),
    4: (0.0, 0.036669, -0.34079, 0.23257, -0.1809, 0.0),
    8: (0.0, 0.26684, -0.034575, 1.4737, -2.6482, 2.123),
    9: (0.0, 0.29253, 0.14564, 0.77288, -0.87913, 0.87415),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (7.1328, 0.1233, 1.5502),  # 1
    (1.0733, 0.2381, None),
    (2.2562, 0.1503, 1.51007),
    (1.151, 1.851, None),
    (9.0597, 0.3921, 1.835),  # 5
    (-3.6828, 0.7895, None),
    (INF, 1.9876, None),
    (-92.0667, 0.1537, 1.51007),
    (-3.9055, 0.1995, None),
    (-2.5272, 0.0498, 1.77164),  # 10
    (1.6638, 0.4407, 1.83498),
    (-2.4943, 0.1135, None),
    (INF, 1.1026, None),
    (4.6424, 0.3471, 1.69408),
    (-3.9228, 0.5699, None),  # 15
    (INF, 1.2088, 1.51633),
    (INF, 0.0, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7310188B2/example-2")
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
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["image"] = focus(lens)
print(json.dumps(out))

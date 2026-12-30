"""Plastic lens of a hand-held code reader, 5 elements, 14 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.7  # no value depends on it
DISTANCE = 42.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 0.0001602096, -8.809186e-07, 6.144941e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 1.524, 1.590087),  # 1
    (INF, 16.3, None),
    (-79.8, 2.2, 1.590087),
    (-14.42, 8.28, None),
    (-8.98, 2.0, 1.590087),  # 5
    (3.67, 0.355, None),
    (6.8, 2.2, 1.493795),
    (-10.06, 0.85, None),
    (-117.0, 1.8, 1.493795),
    (-4.5, 0.6, None),  # 10
    (INF, 0.45, None),
    (INF, 1.524, 1.590087),
    (INF, 11.856, None),
    (INF, 1.0, 1.518721),
    (INF, 0.5, None),  # 15
    (INF, 0.8, 1.518721),
    (INF, 1.1, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6066857A/table-1")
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
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))

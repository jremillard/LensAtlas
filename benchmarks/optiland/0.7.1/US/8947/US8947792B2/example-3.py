"""Compact projection lens, 7.2 mm, example 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.36  # no value depends on it
DISTANCE = 650.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00099869, -0.00089242, 0.00018278, -1.9134e-05),
    2: (0.0, -0.0034793, -0.001303, 0.00046712, -8.2445e-05),
    8: (0.0, -0.0003581, -2.7165e-05, 1.1229e-06, -3.3501e-08),
    9: (0.0, 0.00090945, -3.4104e-05, 8.1759e-07, -2.0735e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (11.4, 2.85, 1.6318),  # 1
    (-12.16, 0.69, None),
    (INF, 1.0, None),
    (-2.23, 0.6, 1.8467),
    (-255.53, 0.1, None),  # 5
    (-39.84, 3.26, 1.713),
    (-4.02, 0.1, None),
    (7.13, 3.8, 1.5101),
    (-12.28, 2.18, None),
    (INF, 6.65, 1.5163),  # 10
    (INF, 0.0, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8947792B2/example-3")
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
out["image"] = focus(lens)
print(json.dumps(out))

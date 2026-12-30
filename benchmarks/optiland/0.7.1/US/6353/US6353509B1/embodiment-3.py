"""Wide-angle lens, 6 elements, f = 1, f/2.2, half field 31.6 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-2.5851025, -5.497821e-05, -1.824476e-09, -3.441003e-13, -1.582309e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.1056, 0.09881, 1.7725),  # 1
    (0.6575, 0.7311, None),
    (1.4342, 0.28021, 1.83481),
    (-1.9158, 0.14116, None),
    (INF, 0.42347, None),  # 5
    (-0.7823, 0.08469, 1.84666),
    (2.3156, 0.03064, None),
    (INF, 0.25579, 1.7725),
    (-1.135, 0.02823, None),
    (28.7723, 0.31221, 1.713),  # 10
    (-1.3856, 0.19374, None),
    (1.9088, 0.27518, 1.49018),
    (-220.2414, 0.1, None),
    (INF, 0.42347, 1.51633),
    (INF, 0.5268, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6353509B1/embodiment-3")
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
out["bf"] = focus(lens)
print(json.dumps(out))

"""Camera lens, 5 elements, 3.3 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.000611713, -8.43925e-07, -1.51377e-07, 9.03392e-09),
    7: (0.0, -0.00122546, 9.0396e-05, 5.27629e-06, 0.0),
    10: (0.0, -0.000503391, 0.000264475, -1.23768e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (687.805, 1.0, 1.492),  # 1
    (3.037, 5.0, None),
    (INF, 1.7, 1.492),
    (INF, 4.3, None),
    (5.108, 2.4, 1.60311),  # 5
    (-5.224, 0.5, None),
    (-3.751, 1.0, 1.583),
    (-10.272, 0.2, None),
    (6.464, 2.5, 1.492),
    (-4.619, 0.5, None),  # 10
    (-3.759, 1.0, 1.84666),
    (-21.191, 1.0, None),
    (INF, 0.8, 1.51633),
    (INF, 2.064158, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5774279A/example-12")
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

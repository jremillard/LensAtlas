"""Projection lens, 9 elements, 65.667 to 66.73 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d15, d19
    1: (6.85, 109.99, 0.0),
    2: (7.42, 106.75, 0.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.5599e-06, -1.7712e-10, 1.8809e-14, 2.5646e-18),
    2: (0.0, 1.465e-06, -1.9004e-10, 1.1032e-14, 1.1052e-18),
    9: (0.0, -2.7881e-08, -2.0727e-10, -5.6576e-14, -2.6915e-18),
    10: (0.0, 3.1478e-06, 4.3065e-10, 8.8376e-14, 7.0679e-18),
    17: (-5.62152, 1.27868e-07, 3.5898e-13, -5.7762e-15, -3.2584e-18),
}  # fmt: skip


def rows(d6, d15, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-530.89, 9.5, 1.49018),  # 1
        (-477.18, 7.32, None),
        (361.45, 5.6, 1.65844),
        (37.841, 50.42, None),
        (58.744, 10.52, 1.59551),  # 5
        (-138.71, d6, None),
        (-100.69, 3.52, 1.51742),
        (-79.005, 13.07, None),
        (-57.823, 4.99, 1.49018),
        (-56.2, 1.5, None),  # 10
        (-70.555, 5.03, 1.80518),
        (65.998, 21.46, 1.51742),
        (-65.998, 0.3, None),
        (-312.32, 12.79, 1.62041),
        (-66.122, d15, None),  # 15
        (INF, 2.0, 1.49018),
        (-74.14, 8.8, None),
        (INF, 2.2, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5812326A/table-7")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
print(json.dumps(out))

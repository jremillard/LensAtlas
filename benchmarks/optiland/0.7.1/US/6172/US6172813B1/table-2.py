"""Projection lens 18 mm for a rear projection screen with a reflective LCD. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 0.91  # no value depends on it
OBJECT_INDEX = 1.50847

ASPHERES = {  # surface: K, A4, A6, A8, A10
    23: (0.4194, -1.28e-05, -2.83e-08, 4.1e-11, -5e-14),
    27: (-1.5309, 4.67e-06, 1.77e-08, -4.57e-12, -2.92e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.8, None),  # 1
    (INF, 40.0, 1.5168),
    (INF, 1.5, None),
    (INF, 2.5, 1.78472),
    (58.57127, 8.8, 1.58913),  # 5
    (-44.27827, 0.5, None),
    (102.6493, 9.4, 1.58913),
    (-34.32682, 2.5, 1.78472),
    (-101.7558, 0.5, None),
    (45.26133, 5.1, 1.5168),  # 10
    (142.304, 17.704, None),
    (INF, 0.0, None),
    (INF, 0.7, 1.5168),
    (INF, 0.125, 1.58),
    (INF, 0.7, 1.5168),  # 15
    (INF, 0.0, None),
    (INF, 12.596, None),
    (INF, 0.0, None),
    (27.40444, 4.0, 1.66446),
    (INF, 0.125, 1.45),  # 20
    (INF, 2.65, 1.66446),
    (51.24619, 19.2, None),
    (30.24837, 4.5, 1.4917),
    (33.3, 10.5, None),
    (-14.45517, 6.8, 1.5168),  # 25
    (-35.82717, 1.55, None),
    (-26.2, 4.3, 1.4917),
    (-66.0, 447.0, None),  # 28
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US6172813B1/table-2")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS, front=OBJECT_INDEX)
out["f"] = focal_length(lens)
print(json.dumps(out))

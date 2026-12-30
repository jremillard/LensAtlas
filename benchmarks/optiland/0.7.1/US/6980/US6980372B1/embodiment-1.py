"""Compact camera lens of three plastic lenses, f/3.4, embodiment 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.3005, -0.864, 13.98, -389.2, 5465.0),
    2: (9.062, 4.608, -155.2, 46150.0, -1069000.0),
    5: (0.1593, 2.511, 681.5, -36530.0, 689600.0),
    6: (-0.2442, 7.378, 65.53, -912.8, 1577.0),
    7: (-1.211, -0.124, 0.5397, 31.75, -39.43),
    8: (-2.361, -5.596, 17.49, -79.91, 431.2),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.296, 0.2704, 1.525),  # 1
    (0.72, 0.0148, None),
    (INF, 0.0123, None),
    (INF, 0.0492, None),
    (-0.31, 0.2459, 1.525),  # 5
    (-0.446, 0.0369, None),
    (1.416, 0.2007, 1.525),
    (1.808, 0.0608, None),
    (INF, 0.114, 1.5),
    (INF, 0.228, None),  # 10
    (INF, -0.0008691042, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6980372B1/embodiment-1")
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

"""Camera lens, 7 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.093  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    14: (-2.129839, -0.0034231, 0.0003008, -1.79e-05),
    15: (-1.2602675, 0.0007732, 4.72e-05, 1.7e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (11.0, 0.7, 1.772),  # 1
    (3.0, 1.91, None),
    (14.96, 0.5, 1.516),
    (2.992, 1.403, None),
    (-3.5, 2.201, 1.804),  # 5
    (-4.74, 0.1, None),
    (5.5, 2.0, 1.749),
    (60.0, 0.543, None),
    (INF, 1.352, None),
    (5.107, 2.5, 1.612),  # 10
    (-3.0, 0.0, None),
    (-3.0, 1.3, 1.805),
    (13.222, 0.187, None),
    (4.358, 2.449, 1.618),
    (-5.745, 1.0, None),  # 15
    (INF, 0.8, 1.516),
    (INF, 1.03, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10185126B2/example-1")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))

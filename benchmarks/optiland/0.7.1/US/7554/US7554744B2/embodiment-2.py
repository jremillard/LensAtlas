"""Zoom lens, 12 elements, 1 mm, f/2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -0.00663762, 0.00309178, -0.00800163, 0.00553125),
    20: (0.0, -0.0142867, -0.00522241, 0.00511481, -0.00423492),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (14.0861, 0.27, 1.90366),  # 1
    (7.0926, 0.923, 1.497),
    (-43.0379, 0.037, None),
    (6.6344, 0.724, 1.603),
    (40.4514, 0.168, None),  # 5
    (33.3053, 0.112, 1.883),
    (1.8894, 0.762, None),
    (-7.1286, 0.13, 1.883),
    (7.6737, 0.186, None),
    (4.3547, 0.373, 1.94596),  # 10
    (33.4058, 8.395, None),
    (INF, 0.223, None),
    (2.7649, 0.233, 1.58313),
    (27.5363, 1.641, None),
    (-35.1305, 0.385, 1.7433),  # 15
    (-1.2655, 0.074, 1.64769),
    (-7.4522, 0.279, None),
    (13.1023, 0.093, 1.883),
    (2.7925, 0.279, None),
    (2.8183, 0.506, 1.8042),  # 20
    (-2.7342, 0.093, 1.90366),
    (-41.2661, 2.196, None),
    (INF, 0.388, 1.5168),
    (INF, 0.151077, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7554744B2/embodiment-2")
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

"""Lens of an electronic camera with a finder branch, 4.22 mm, f/2.5, table 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5  # not given in the patent
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, -0.0009, -1.34e-06, -1.99e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (22.606, 1.46, 1.84666),  # 1
    (INF, 0.57, None),
    (-40.0, 1.3, 1.6691),
    (5.0, 13.24, None),
    (6.123, 1.5, 1.804),  # 5
    (-55.21, 0.59, None),
    (-9.763, 0.8, 1.68893),
    (5.0, 1.54, None),
    (11.19, 1.8, 1.72916),
    (-8.146, 0.8, None),  # 10
    (INF, 5.6, 1.51633),
    (INF, 0.79, None),
    (11.05, 2.0, 1.7725),
    (-11.05, 0.18, None),
    (-7.9, 0.8, 1.84666),  # 15
    (-128.179, 0.4, None),
    (INF, 1.2, 1.51633),
    (INF, 1.37, 1.49782),
    (INF, 0.1, None),
    (INF, 0.75, 1.51633),  # 20
    (INF, 1.19, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6081374A/table-3")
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

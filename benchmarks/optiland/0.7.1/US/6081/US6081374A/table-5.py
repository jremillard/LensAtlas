"""Lens of an electronic camera with a finder branch, 4.27 mm, f/2.5, table 5. Optiland 0.7.1.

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
    1: (0.0, 0.000491, 0.0, -7.2e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (100.0, 1.3, 1.66625),  # 1
    (4.624, 2.33, None),
    (6.7, 1.2, 1.78472),
    (8.58, 12.64, None),
    (6.818, 1.75, 1.804),  # 5
    (-117.78, 0.2, None),
    (-13.7, 0.8, 1.68893),
    (6.08, 0.26, None),
    (11.166, 1.7, 1.7725),
    (-11.166, 0.8, None),  # 10
    (INF, 5.6, 1.51633),
    (INF, 0.99, None),
    (11.306, 2.17, 1.72916),
    (-11.306, 0.08, None),
    (-9.68, 0.8, 1.84666),  # 15
    (INF, 0.7, None),
    (INF, 1.2, 1.51633),
    (INF, 1.37, 1.49782),
    (INF, 0.1, None),
    (INF, 0.75, 1.51633),  # 20
    (INF, 1.2, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6081374A/table-5")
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

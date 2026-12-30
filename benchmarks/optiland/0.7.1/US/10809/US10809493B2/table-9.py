"""Wide-angle lens, 5 elements, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -0.002734, -0.0001051, -6.441e-06, 6.945e-07, -1.922e-08, 4.94e-11),
    2: (-1.23, 0.000652, -0.0007479, -9.899e-05, 5.398e-05, -6.672e-06, 2.843e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (4.989, 3.01, 1.814),  # 1
    (1.828, 3.212, None),
    (10.922, 4.052, 1.835),
    (-8.21, 1.049, None),
    (INF, 0.1, None),  # 5
    (6.812, 2.75, 1.5),
    (-4.934, 0.116, None),
    (-4.794, 0.6, 1.946),
    (-15.086, 2.291, None),
    (6.907, 1.762, 1.883),  # 10
    (17.579, 2.057, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10809493B2/table-9")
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

"""Miniature camera lens, 4 elements, 4.64 mm, f/3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (6.048, -0.023202, 0.015183, -0.014985, 0.0, 0.0),
    2: (50.0, -0.0069514, 0.018138, 0.0, 0.0, 0.0),
    3: (50.0, -0.054124, 0.019003, 0.0041615, 0.0, 0.0),
    4: (-16.561, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (20.025, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-3.5143, -0.053921, 0.017254, -0.0038568, 0.00057881, -8.7763e-06),
    7: (-2.1331, -0.082782, 0.018921, -0.0021964, 6.8121e-05, 4.4022e-06),
    8: (-3.9004, -0.04889, 0.0099901, -0.0012833, 7.7385e-05, -1.7338e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.521, 0.73, 1.58913),  # 1
    (-32.328, 0.73, None),
    (-10.204, 0.68, 1.583),
    (3.166, 0.27, None),
    (10.407, 1.81, 1.5318),  # 5
    (-1.263, 0.1, None),
    (2.854, 0.75, 1.583),
    (1.022, 1.0, None),
    (INF, 0.5, 1.51633),
    (INF, 0.655829, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7215492B2/example-2")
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

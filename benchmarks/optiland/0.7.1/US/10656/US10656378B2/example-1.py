"""Wide-angle lens, 5 elements, 0.93 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.046  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, -0.001548087, -0.01771412, 0.008041703, -0.001646977, 0.0001647444, -6.491633e-06),
    4: (-10.4, 0.2336991, -0.09614101, 0.01168752, 0.0, 0.0, 0.0),
    5: (0.0, 0.111954, 0.005558553, -0.01555787, 0.002861995, -2e-16, 0.0),
    6: (0.0, 0.1003553, -0.01645894, 0.02440992, 0.0, 0.0, 0.0),
    10: (0.0, -0.04806784, -0.1172421, 0.1129415, -0.08265675, 0.0, 0.0),
    11: (0.0, 0.002241104, -0.03769237, 0.01371282, -0.007167589, 0.001537473, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (11.0636, 1.0, 1.744),  # 1
    (2.8886, 2.9813, None),
    (28.0, 0.5, 1.544),
    (1.8, 0.287, None),
    (7.4239, 2.0713, 1.661),  # 5
    (30.5101, 1.0668, None),
    (INF, 0.3597, None),
    (2.0779, 1.691, 1.553),
    (-1.7978, 0.05, None),
    (-1657.81, 0.773, 1.661),  # 10
    (27.3866, 0.3302, None),
    (INF, 0.61, 1.517),
    (INF, 1.2488, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10656378B2/example-1")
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

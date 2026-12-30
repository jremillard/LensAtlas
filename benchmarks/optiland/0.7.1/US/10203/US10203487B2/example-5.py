"""Wide-angle lens, 8 elements, 1.693 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.085  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 0.00075025, -1.2247e-05, 0.0, 0.0),
    8: (1.4859, 0.00068766, -8.8345e-07, 0.0, 0.0),
    15: (0.3253, -0.002393, 4.826e-05, 0.0, 0.0),
    16: (0.0, 0.0019477, 8.042e-05, -8.9e-06, 6.4376e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (16.612, 1.0, 1.816),  # 1
    (6.863, 2.81, None),
    (14.662, 0.9, 1.816),
    (4.664, 3.057, None),
    (-24.071, 0.8, 1.8061),  # 5
    (7.109, 0.917, None),
    (26.046, 3.0, 1.92286),
    (-8.393, 4.874, None),
    (INF, 0.1, None),
    (10.41, 1.0, 1.58913),  # 10
    (-6.396, 0.771, None),
    (-5.002, 0.7, 1.84666),
    (4.527, 1.771, 1.62041),
    (-60.009, 0.1, None),
    (8.0, 3.2, 1.6968),  # 15
    (-4.236, 1.0, None),
    (INF, 1.8, 1.51633),
    (INF, 3.0, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10203487B2/example-5")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))

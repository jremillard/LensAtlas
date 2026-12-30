"""Wide-angle lens for a digital camera that crops the picture, 6.2 mm, f/2.8, 66 degrees, example 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.0207349, -0.00311203, 0.000645668, -2.93473e-05),
    2: (0.0, -0.0904865, -0.0199061, 0.011552, -0.00200661),
    3: (0.0, -0.00430515, -0.00646436, -0.00408943, 0.00301034),
    4: (0.0, 0.0802177, 0.021715, -0.0239666, 0.020808),
    9: (0.0, -0.00516148, 0.00629471, -0.00131571, 0.000144411),
    10: (0.0, -0.0582037, 0.00988067, -0.00114654, 9.81833e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (5.319, 2.014, 1.493),  # 1
    (1.923, 0.641, None),
    (1.642, 1.0, 1.493),
    (9.08, 0.518, None),
    (INF, 0.469, None),  # 5
    (19.707, 0.773, 1.7985),
    (3.347, 1.658, 1.67249),
    (-5.187, 0.729, None),
    (-25.519, 1.598, 1.493),
    (6.344, 0.8, None),  # 10
    (INF, 0.3, 1.5168),
    (INF, 0.502, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6867933B2/example-2")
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

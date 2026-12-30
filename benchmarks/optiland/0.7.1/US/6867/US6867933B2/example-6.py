"""Wide-angle lens for a digital camera that crops the picture, 4.72 mm, f/2.8, 110 degrees, example 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -0.00829738, -0.00136484, -0.000228964, 2.7229e-05),
    4: (0.0, -0.0404258, -0.0211476, 0.00957667, -0.00217707),
    11: (0.0, -0.018245, 0.00428736, -0.000739027, 6.11585e-05),
    12: (0.0, -0.0719439, 0.0155023, -0.00180339, 0.000121327),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (14.185, 1.0, 1.81083),  # 1
    (6.801, 0.5, None),
    (3.166, 2.442, 1.85),
    (1.782, 0.431, None),
    (31.3, 1.236, 1.68044),  # 5
    (-3.947, 0.533, None),
    (INF, 0.1, None),
    (4.602, 1.869, 1.7545),
    (-3.0, 1.0, 1.7985),
    (16.816, 0.069, None),  # 10
    (3.391, 1.72, 1.493),
    (44.496, 0.8, None),
    (INF, 0.3, 1.5168),
    (INF, 0.5, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6867933B2/example-6")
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

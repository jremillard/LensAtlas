"""Camera lens, 14 elements, 1 mm, f/1.37. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    19: (-1.0, -0.19841448, -0.021897588),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.6, 0.162, 1.62),  # 1
    (4.22, 0.03, None),
    (4.22, 0.078, 1.63),
    (1.305, 0.499, None),
    (6.2, 0.09, 1.62),  # 5
    (1.63, 0.294, None),
    (-36.01, 0.232, 1.67),
    (-2.79, 0.003, None),
    (3.76, 0.0908, 1.713),
    (1.18, 0.534, None),  # 10
    (-1.11, 0.186, 1.74),
    (-1.49, 0.01, None),
    (4.22, 0.411, 1.73),
    (-2.03, 0.013, None),
    (1.437, 0.667, 1.744),  # 15
    (4.917, 0.052, None),
    (12.55, 0.105, 1.756),
    (1.342, 0.32, None),
    (INF, 0.157, 1.548),
    (-3.119, 0.079, None),  # 20
    (-2.837, 0.075, 1.805),
    (1.691, 0.32, 1.51),
    (-2.068, 0.004, None),
    (-21.43, 0.172, 1.713),
    (-2.47, 0.004, None),  # 25
    (-29.95, 0.175, 1.713),
    (-1.932329, 1.37816, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4025169A/example-6")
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

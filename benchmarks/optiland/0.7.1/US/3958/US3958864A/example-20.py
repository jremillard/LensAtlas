"""Camera lens, 9 elements, 1 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4
    14: (-1.0, -0.2853254),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.69309, 0.085974, 1.713),  # 1
    (0.99881, 0.450561, None),
    (-5.49747, 0.396119, 1.69895),
    (-2.24026, 0.14172, None),
    (0.93354, 0.067124, 1.78831),  # 5
    (0.63618, 0.320987, None),
    (1.06005, 0.318496, 1.744),
    (-0.79246, 0.245433, 1.60342),
    (1.77608, 0.070917, None),
    (-6.91419, 0.137889, 1.717),  # 10
    (-1.53242, 0.310259, None),
    (-0.65771, 0.049539, 1.80518),
    (97.41345, 0.03475, None),
    (-3.5711, 0.116893, 1.63854),
    (-0.78609, 0.008084, None),  # 15
    (-4.64307, 0.153137, 1.78831),
    (-0.9094, 1.3601, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3958864A/example-20")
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

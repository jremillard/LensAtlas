"""Zoom lens for a digital camera, 4.2-7.8 mm, embodiment 1, example 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.21  # no value depends on it

POSITIONS = {  # d4, d9, d11, d15
    1: (9.6, 3.2, 1.9, 0.8),
    2: (5.0, 4.65, 1.94, 0.8),
    3: (2.7, 6.6, 1.5, 0.8),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (11.760782, 0.000993564, -0.000141087, 1.57424e-05, -7.51692e-07),
    4: (-6.633252, -9.54146e-05, -0.000178966, 1.75543e-05, -1.10486e-06),
    8: (-1.840994, 0.000755901, -0.000168083, -6.37654e-05, 1.35175e-05),
    9: (27.356347, 0.00564702, -0.000256636, 0.000103222, -8.79959e-05),
    10: (-7730.317375, 0.000205234, -0.000726223, 1.25951e-05, 1.25507e-05),
    11: (-159.156305, -0.00501327, 0.00135939, -0.000359596, 3.73875e-05),
}  # fmt: skip


def rows(d4, d9, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (241.656, 0.7, 1.62041),  # 1
        (4.005, 1.31, None),
        (19.908, 1.77, 1.607),
        (-48.877, d4, None),
        (INF, 0.6, None),  # 5
        (3.461, 2.28, 1.62041),
        (-8.011, 0.105, None),
        (-7.354, 0.83, 1.607),
        (9.56, d9, None),
        (-115.845, 1.24, 1.5247),  # 10
        (-12.632, d11, None),
        (INF, 0.48, 1.5168),
        (INF, 0.2, None),
        (INF, 0.5, 1.5168),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6853498B2/embodiment-1-example-3")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))

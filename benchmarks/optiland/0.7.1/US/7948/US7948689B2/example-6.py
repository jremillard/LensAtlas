"""Miniature camera lens, 2 elements, 2.798 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.999286
DISTANCE = 1000.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-10.7582, 1.60088, -5.65354, 18.8617, -35.994, 29.4989, 0.0, 0.0),
    4: (-6.37592, 0.412421, 0.0255112, 3.99693, -15.3317, 16.1467, 154.753, -306.039),
    5: (-3.78181, -0.251482, -0.172147, -0.00255663, 0.388575, -2.6481, 0.0, 0.0),
    6: (30.0, -0.0238848, -0.0143288, -0.0167873, 0.0108548, -0.00260037, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.05, None),  # 1
    (INF, -0.132, None),
    (0.926, 0.686, 1.61154),
    (1.659, 0.473, None),
    (-8.319, 1.404, 1.61154),  # 5
    (-120.384, 0.168, None),
    (INF, 0.5, 1.51633),
    (INF, 0.133, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US7948689B2/example-6")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
out["f_e1"] = focal_length(build(ROWS[2:4], first=3))
out["f_e2"] = focal_length(build(ROWS[4:6], first=5))
lens = build(ROWS, angle=31.184)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

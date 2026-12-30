"""Camera lens, 6 elements, 10.3 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 3.53952

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.5963, 0.00027434, 4.0423e-06, 1.7001e-07, 1.0858e-08),
    14: (-12.0203, -0.00030335, 1.0309e-05, -1.5359e-07, 1.0836e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (160.4134, 1.52, 1.51633),  # 1
    (-160.4538, 2.1336, None),
    (23.9005, 1.1, 1.58313),
    (4.468, 3.19, None),
    (8.8845, 3.0, 1.7495),  # 5
    (59.7352, 0.3, None),
    (INF, 1.7, None),
    (INF, 1.05, None),
    (INF, 1.25, None),
    (-10.3948, 1.0, 1.8081),  # 10
    (53.0153, 2.7, 1.755),
    (-10.8113, 0.4, None),
    (22.9281, 2.99, 1.59201),
    (-14.0952, 10.5627, None),
    (INF, 0.5, 1.51633),  # 15
    (INF, 1.11, None),
    (INF, 1.59, 1.51633),
    (INF, 0.3, None),
    (INF, 0.7, 1.51633),
    (INF, 0.6862, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US9001441B2/example-6")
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
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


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
# From surface 14, the last one with power.
out["bf"] = focus(lens) + sum(thickness for _, thickness, _ in ROWS[13:-1])
lens = build(ROWS, angle=39.305)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

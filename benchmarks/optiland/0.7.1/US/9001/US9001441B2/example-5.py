"""Camera lens, 6 elements, 10.3 mm, f/2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 3.5274

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.6344, 0.00026809, 1.6171e-06, 2.8446e-07, 2.2563e-10),
    14: (-12.1665, -0.00039072, 1.3411e-05, -2.246e-07, 1.809e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (367.5465, 1.0, 1.603),  # 1
    (-368.4597, 1.485, None),
    (21.2966, 1.1, 1.58313),
    (4.4652, 3.35, None),
    (9.2118, 3.5, 1.7495),  # 5
    (129.9098, 0.3, None),
    (INF, 1.7, None),
    (INF, 1.6, None),
    (INF, 0.7, None),
    (-10.787, 1.1, 1.8081),  # 10
    (46.2743, 2.75, 1.755),
    (-11.6441, 0.4, None),
    (25.7948, 2.95, 1.59201),
    (-13.3762, 10.6489, None),
    (INF, 0.5, 1.51633),  # 15
    (INF, 1.11, None),
    (INF, 1.59, 1.51633),
    (INF, 0.3, None),
    (INF, 0.7, 1.51633),
    (INF, 0.6663, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US9001441B2/example-5")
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
lens = build(ROWS, angle=39.3)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

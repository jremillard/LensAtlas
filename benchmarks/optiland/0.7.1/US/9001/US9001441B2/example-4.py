"""Camera lens, 6 elements, 10.3 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 3.56401

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.3952, -2.4225e-05, -1.1037e-05, 5.0943e-07, -1.892e-08),
    14: (-12.3728, -0.00031719, 1.0532e-05, -1.6628e-07, 1.2559e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (290.4936, 1.0, 1.5168),  # 1
    (-290.7707, 1.2865, None),
    (19.6032, 1.1, 1.58913),
    (4.4561, 3.25, None),
    (9.1671, 3.75, 1.7495),  # 5
    (79.1129, 0.3, None),
    (INF, 1.7, None),
    (INF, 1.05, None),
    (INF, 1.25, None),
    (-11.3274, 1.15, 1.8081),  # 10
    (44.4829, 2.75, 1.755),
    (-11.5221, 0.5, None),
    (23.9759, 3.0, 1.59201),
    (-14.2191, 10.5135, None),
    (INF, 0.5, 1.51633),  # 15
    (INF, 1.11, None),
    (INF, 1.59, 1.51633),
    (INF, 0.3, None),
    (INF, 0.7, 1.51633),
    (INF, 0.6702, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US9001441B2/example-4")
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

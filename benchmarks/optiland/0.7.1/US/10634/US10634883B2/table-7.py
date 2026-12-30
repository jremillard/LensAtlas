"""Wide-angle lens, 3 elements, 1 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.333084

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.503, -0.00448164, -0.062673, 0.0035032, -6.74706e-05),
    5: (0.0, 0.0144732, -0.00622086, -0.236962, -1.41656),
    6: (0.0, 0.124568, -0.0321802, -0.00424117, 0.00514203),
    7: (0.0, 0.0260702, 0.0775526, 0.0148074, 0.00732233),
    8: (0.0, 0.0777282, 0.0622935, 0.034589, 0.00491676),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.48, 1.5311),  # 1
    (1.105, 1.58, None),
    (INF, 0.09, None),
    (INF, 0.05, None),
    (3.149, 0.88, 1.5311),  # 5
    (-1.371, 0.08, None),
    (-7.919, 0.9, 1.5311),
    (-1.552, 1.67, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10634883B2/table-7")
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


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=75.55)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

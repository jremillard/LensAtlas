"""Wide-angle lens, 3 elements, 1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.359159

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -0.000231769, -0.000910088, 0.0),
    2: (-0.605, 0.461074, -0.729781, 0.594058),
    5: (0.0, 0.0233654, -0.000413962, 0.400131),
    6: (0.0, 0.193326, 0.00650055, 0.000475639),
    7: (0.0, 0.111582, -0.0797424, -0.00103218),
    8: (0.0, 0.179893, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (22.773, 0.34, 1.5311),  # 1
    (0.69, 0.34, None),
    (INF, 0.06, None),
    (INF, 0.03, None),
    (2.744, 0.87, 1.5311),  # 5
    (-0.948, 0.34, None),
    (5.693, 0.88, 1.5311),
    (-1.335, 1.21, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10488634B2/table-8")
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
lens = build(ROWS, angle=75.3)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

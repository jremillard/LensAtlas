"""Miniature camera lens, 3 elements, 1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.357145

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.506, 0.0249303, -0.165804, -0.00817929),
    5: (0.0, 0.00406863, -0.0277862, 0.0496505),
    6: (0.0, 0.208893, -0.0146238, -0.000437321),
    7: (0.0, 0.00556857, 0.0685067, -0.0519155),
    8: (0.0, 0.0282204, 0.0465747, 0.0351238),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.38, 1.5311),  # 1
    (0.785, 0.69, None),
    (INF, 0.07, None),
    (INF, 0.04, None),
    (3.66, 1.01, 1.5311),  # 5
    (-1.016, 0.13, None),
    (-6.381, 0.79, 1.5311),
    (-1.32, 1.65, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10634883B2/table-4")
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
lens = build(ROWS, angle=82.3)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

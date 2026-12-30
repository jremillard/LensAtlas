"""Wide-angle lens, 3 elements, 1 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.286296

ASPHERES = {  # surface: K, A4, A6
    2: (-0.692, 0.0, 0.0),
    5: (0.0, -0.0915239, -0.0218331),
    6: (0.0, 0.111641, -0.0964841),
    7: (0.0, -0.0101157, 0.0176664),
    8: (0.0, 0.0633405, 0.0959001),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (79.29, 0.36, 1.5311),  # 1
    (0.708, 0.59, None),
    (INF, 0.06, None),
    (INF, 0.04, None),
    (3.451, 0.89, 1.5311),  # 5
    (-0.965, 0.12, None),
    (-14.092, 0.66, 1.5311),
    (-1.438, 1.63, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10634883B2/table-9")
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
lens = build(ROWS, angle=70.45)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

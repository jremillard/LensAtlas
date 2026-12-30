"""Wide-angle lens, 3 elements, 1.0056 mm, f/4.17. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.241124

ASPHERES = {  # surface: K, A4, A6
    2: (-0.6, 0.0, 0.0),
    3: (0.0, -0.0656108, -0.0306597),
    4: (0.0, -0.0322162, 0.0335773),
    8: (0.0, 0.152816, 0.273336),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (62.23, 0.47, 1.5311),  # 1
    (1.094, 0.9, None),
    (2.522, 1.12, 1.636),
    (-26.555, 0.39, None),
    (INF, 0.07, None),  # 5
    (INF, 0.06, None),
    (1.575, 0.6, 1.5311),
    (-1.319, 1.43, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10634884B2/table-4")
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
lens = build(ROWS, angle=76.17)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

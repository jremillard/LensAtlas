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
EPD = 0.333907

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.918, -0.0132212, -0.00735911, 0.0705245),
    5: (0.0, 0.0212156, -0.0080956, -0.700139),
    6: (0.0, 0.0590494, -0.00196648, -0.000979756),
    7: (0.0, 0.00354593, 0.000101067, -0.00290657),
    8: (0.0, 0.0806196, 0.0153753, -0.000725261),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (17.206, 0.38, 1.5311),  # 1
    (0.705, 0.61, None),
    (INF, 0.07, None),
    (INF, 0.06, None),
    (4.298, 1.12, 1.5311),  # 5
    (-1.154, 0.13, None),
    (3.599, 1.0, 1.5311),
    (-2.072, 1.52, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10488634B2/table-13")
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
lens = build(ROWS, angle=70.4)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

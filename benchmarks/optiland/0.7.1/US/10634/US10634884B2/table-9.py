"""Wide-angle lens, 3 elements, 1.006 mm, f/3.37. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.298513

ASPHERES = {  # surface: K, A4, A6
    2: (-0.5, 0.0, 0.0),
    3: (0.0, -0.0420293, -0.0759411),
    8: (0.0, 0.00145942, -0.0248153),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (64.797, 0.49, 1.5311),  # 1
    (1.181, 1.21, None),
    (1.926, 1.16, 1.651),
    (-330.631, 0.07, None),
    (INF, 0.07, None),  # 5
    (INF, 0.08, None),
    (4.688, 0.76, 1.5311),
    (-0.948, 1.39, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10634884B2/table-9")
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
lens = build(ROWS, angle=78.7)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

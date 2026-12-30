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
EPD = 0.285531

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.5, -0.0099655, -0.0720064, 0.0),
    5: (0.0, 0.0610616, -0.0221577, 0.0),
    6: (0.0, 0.143943, -0.0544014, 0.0),
    7: (0.0, 0.0168945, 0.0634064, -0.0124807),
    8: (0.0, 0.0723605, 0.0534388, 0.0339609),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.46, 1.5311),  # 1
    (1.042, 1.47, None),
    (INF, 0.08, None),
    (INF, 0.05, None),
    (3.369, 0.86, 1.5311),  # 5
    (-1.332, 0.08, None),
    (-7.713, 0.86, 1.5311),
    (-1.519, 1.71, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10634883B2/table-6")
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
lens = build(ROWS, angle=81.4)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

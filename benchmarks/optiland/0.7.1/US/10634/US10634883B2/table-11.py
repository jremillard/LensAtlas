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
EPD = 0.283716

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.666, 0.00137171, -0.00784849, 0.00219982),
    5: (0.0, -0.117706, -0.0103047, -0.33445),
    6: (0.0, 0.0707155, -0.0915658, -0.000411372),
    7: (0.0, -0.0255251, 0.0141509, -0.00987122),
    8: (0.0, 0.0891479, 0.0702594, 0.00435219),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-24.268, 0.36, 1.5311),  # 1
    (0.805, 0.79, None),
    (INF, 0.07, None),
    (INF, 0.04, None),
    (2.484, 0.92, 1.5311),  # 5
    (-0.981, 0.12, None),
    (-26.188, 0.5, 1.5311),
    (-2.091, 1.6, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10634883B2/table-11")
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
lens = build(ROWS, angle=75.45)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

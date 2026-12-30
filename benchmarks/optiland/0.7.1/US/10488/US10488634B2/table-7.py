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
EPD = 0.357723

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.587, -0.000183382, -8.43488e-05, 0.0, 0.0),
    2: (-0.409, 0.1987, -0.336079, -0.0247935, -0.000752185),
    5: (16.317, 0.0942936, 0.0214734, 0.0182138, -0.0849038),
    6: (0.0, 0.145045, -0.00148681, -0.00124179, 2.79708e-05),
    7: (0.0, 0.0505761, -0.0323424, -0.000313264, -0.00209067),
    8: (0.0, 0.0801524, 0.0149181, -0.000172602, 9.04664e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (10.186, 0.38, 1.5311),  # 1
    (0.811, 0.61, None),
    (INF, 0.07, None),
    (INF, 0.04, None),
    (6.128, 1.06, 1.5311),  # 5
    (-1.09, 0.13, None),
    (6.366, 0.95, 1.5311),
    (-1.516, 1.433913, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10488634B2/table-7")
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
lens = build(ROWS, angle=80.3)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

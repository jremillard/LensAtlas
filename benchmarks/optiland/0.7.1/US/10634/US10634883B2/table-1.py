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
EPD = 0.285444

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.0, -0.0318108, -0.0216343, 0.0194202),
    5: (0.0, -0.099744, 0.0234293, 2.00441),
    6: (0.0, 0.0162005, -0.00110797, -0.000903699),
    7: (0.0, -0.0543199, -0.0069639, -0.0232722),
    8: (0.0, 0.0861221, 1.24812e-05, 0.000566481),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.4, 1.5311),  # 1
    (0.758, 0.82, None),
    (INF, 0.07, None),
    (INF, 0.04, None),
    (4.718, 0.98, 1.5311),  # 5
    (-1.07, 0.13, None),
    (-13.493, 0.72, 1.5311),
    (-1.516, 1.79, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10634883B2/table-1")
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
lens = build(ROWS, angle=80.35)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

"""Wide-angle lens, 7 elements, 4.22 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.50714

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    13: (12.438, -0.00445, 4e-05, -6.21e-06, 6.72e-07, -2.04e-08),
    14: (27.743, -0.0035, 8.4e-05, -2.19e-06, 1.67e-07, -4.4e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (13.85, 2.63, 1.76),  # 1
    (4.28, 2.79, None),
    (-59.56, 0.8, 1.55),
    (4.44, 1.0, None),
    (12.19, 3.92, 2.0),  # 5
    (164.62, 0.81, None),
    (INF, 0.44, None),
    (10.36, 3.6, 1.6),
    (-3.39, 0.79, 1.72),
    (-7.57, 0.1, None),  # 10
    (13.58, 2.85, 1.5),
    (-8.63, 1.7, None),
    (-20.17, 1.2, 1.68),
    (-400.0, 1.95, None),
    (INF, 0.21, 1.52),  # 15
    (INF, 3.02, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11675153B2/table-7")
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
lens = build(ROWS, angle=67.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

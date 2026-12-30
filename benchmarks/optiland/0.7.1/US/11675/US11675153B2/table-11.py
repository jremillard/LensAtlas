"""Wide-angle lens, 7 elements, 4.03 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.43929

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    15: (99.0, -0.00186, -0.000105, 2.82e-05, -5.11e-06, 4.61e-07, -2.14e-08, 3.99e-10),
    16: (-99.0, -0.00115, -1.26e-05, 1.12e-06, -1.77e-07, 1.14e-08, -3.51e-10, 4.11e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (12.69, 1.88, 1.73),  # 1
    (4.58, 2.99, None),
    (-85.96, 0.55, 1.5),
    (4.88, 1.18, None),
    (32.5, 3.5, 2.0),  # 5
    (-18.84, 1.66, None),
    (INF, 1.04, None),
    (-69.37, 2.64, 1.6),
    (-2.8, 0.55, 1.7),
    (-6.91, 0.1, None),  # 10
    (13.16, 2.67, 1.5),
    (-8.06, 1.09, None),
    (INF, 0.21, 1.523),
    (INF, 2.84, None),
    (-40.34, 2.51, 1.805),  # 15
    (-146.6, 2.4, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11675153B2/table-11")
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
lens = build(ROWS, angle=66.5)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

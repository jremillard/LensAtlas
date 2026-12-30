"""Camera lens, 7 elements, 8.48 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 2.14156

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-2.8731, 0.00082291, -5.3435e-05, 1.1864e-06, -1.3089e-08, 7e-11),
    2: (-1.6468, 0.0016216, -9.343e-05, 2.7586e-06, -3.5852e-08, 3.2e-10),
    9: (0.1015, 1.1305e-05, -4.7788e-08, -9.7165e-09, 2.1142e-10, -2.4942e-12),
    12: (40.9213, 0.00045921, 4.5781e-06, -2.938e-07, 2.2168e-08, -5.8381e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (5.57, 1.74, 1.81),  # 1
    (3.5, 6.9, None),
    (80.0, 0.95, 1.49),
    (11.2, 1.54, 1.88),
    (20.3, 3.6, None),  # 5
    (INF, 1.48, None),
    (25.3, 2.0, 1.62),
    (-15.3, 0.2, None),
    (10.0, 3.9, 1.62),
    (-37.5, 2.1, 1.76),  # 10
    (5.8, 3.3, 1.74),
    (35.2, 2.7, None),
    (INF, 0.55, 1.52),
    (INF, 2.5, None),
    (INF, 0.4, 1.52),  # 15
    (INF, 1.1899, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11971608B2/table-10")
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
lens = build(ROWS, angle=34.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

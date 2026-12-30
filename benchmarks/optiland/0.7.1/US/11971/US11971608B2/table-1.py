"""Camera lens, 7 elements, 8.17 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 2.07114

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-2.942, 0.0008348, -5.3243e-05, 1.1923e-06, -1.3009e-08, 2.7958e-11),
    2: (-1.8385, 0.0015784, -9.2271e-05, 2.772e-06, -3.609e-08, 4.2503e-10),
    9: (0.1271, 1.287e-05, 1.1325e-07, -6.5153e-09, 2.4474e-10, -5.7789e-12),
    12: (63.8852, 0.00041496, 4.5565e-06, -2.5358e-07, 2.1886e-08, -6.2819e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (5.76, 1.6, 1.81),  # 1
    (3.85, 7.6, None),
    (-9.33, 2.43, 1.49),
    (-51.4, 3.7, 1.88),
    (-18.2, 0.6, None),  # 5
    (INF, -0.2, None),
    (15.7, 3.1, 1.62),
    (-26.0, 0.2, None),
    (11.5, 3.8, 1.62),
    (-19.9, 2.2, 1.76),  # 10
    (6.0, 3.0, 1.74),
    (42.4, 2.7, None),
    (INF, 0.55, 1.52),
    (INF, 2.5, None),
    (INF, 0.4, 1.52),  # 15
    (INF, 1.1, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11971608B2/table-1")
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
lens = build(ROWS, angle=34.4)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))

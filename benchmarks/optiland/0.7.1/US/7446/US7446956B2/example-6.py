"""Zoom lens, 7 elements, 4.81 to 17 mm, f/2.79 to 5.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5

POSITIONS = {  # entrance pupil diameter, d4, d12, d16
    1: (1.2025, 15.89339, 4.44648, 0.519045),
    2: (2.19999, 7.07705, 9.14984, 0.518919),
    3: (4.25001, 1.9505, 18.8159, 0.518515),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.85, 0.00024619, 5.6757e-06, -2.2083e-07, 2.8605e-09),
    3: (0.83, 3.0191e-05, 0.0, 0.0, 0.0),
    6: (-0.6948, 2.2123e-05, 0.0, 0.0, 0.0),
    13: (1.839, -0.0001082, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (67.0, 1.1, 1.8208),  # 1
        (4.8227, 2.6, None),
        (11.8932, 1.75, 1.9068),
        (33.3246, d4, None),
        (INF, 0.4, None),  # 5
        (5.5196, 1.8, 1.6935),
        (-91.2466, 0.3, None),
        (8.8018, 1.6, 1.883),
        (-13.7085, 0.6, 2.0033),
        (3.9205, 0.7, None),  # 10
        (10.9202, 1.3, 1.59551),
        (-54.5371, d12, None),
        (13.057, 1.7, 1.49782),
        (-95.7012, 2.89606, None),
        (INF, 0.5, 1.5168),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US7446956B2/example-6")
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
epd, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
lens = build(table, epd=epd, angle=38.65)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

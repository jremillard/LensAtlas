"""Zoom lens, 7 elements, 4.81 to 16.5 mm, f/2.85 to 5.57. Optiland 0.7.1.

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
    1: (1.2025, 15.99238, 4.57204, 0.524968),
    2: (2.2, 7.01473, 9.5495, 0.524888),
    3: (4.125, 1.96414, 19.15514, 0.524594),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.85, 0.00023056, 6.0829e-06, -2.2169e-07, 2.8008e-09),
    3: (0.6183, 3.4632e-05, 0.0, 0.0, 0.0),
    6: (-0.5078, -5.7469e-05, 0.0, 0.0, 0.0),
    13: (1.9326, -0.00012678, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (61.3209, 1.1, 1.8208),  # 1
        (4.8836, 2.65, None),
        (11.6093, 1.75, 1.9068),
        (28.8813, d4, None),
        (INF, 0.4, None),  # 5
        (5.6241, 1.75, 1.76802),
        (-208.7299, 0.35, None),
        (14.021, 1.55, 1.755),
        (-10.7163, 0.6, 1.90366),
        (4.2526, 0.7, None),  # 10
        (10.3293, 1.3, 1.57957),
        (-22.9794, d12, None),
        (13.5832, 1.7, 1.49782),
        (-91.904, 3.40584, None),
        (INF, 0.5, 1.5168),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US7446956B2/example-8")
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
lens = build(table, epd=epd, angle=38.7)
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

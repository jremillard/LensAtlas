"""Zoom lens, 7 elements, 5.25 to 24.91 mm, f/1.86 to 5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5

POSITIONS = {  # entrance pupil diameter, d4, d13, d15
    1: (2.82258, 19.6486, 4.8443, 2.8508),
    2: (3.32857, 7.2725, 13.5334, 2.2801),
    3: (4.23639, 1.63, 30.1052, 2.0561),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.7382, 1.17435e-05, 1.31694e-06, -4.48411e-08, 3.76222e-10),
    3: (0.0, -5.84911e-05, -3.75428e-08, 4.84872e-10, 0.0),
    4: (0.0, -8.03957e-05, 0.0, 0.0, 0.0),
    6: (-0.5703, 0.0, 2.50421e-09, 0.0, 0.0),
    7: (0.0, 5.581669e-05, -5.00534e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d13, d15):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-325.23, 0.7, 1.81),  # 1
        (6.4609, 3.6126, None),
        (14.8609, 1.55, 2.1478),
        (25.2256, d4, None),
        (INF, 0.35, None),  # 5
        (7.9487, 2.55, 1.72903),
        (-103.5336, 0.1, None),
        (9.3639, 2.6, 1.7725),
        (-25.2879, 0.6, 2.001),
        (5.2126, 1.0513, None),  # 10
        (20.5, 1.9, 1.57957),
        (-23.149, 0.3, None),
        (INF, d13, None),
        (24.8104, 2.0, 1.603),
        (-35.771, d15, None),  # 15
        (INF, 0.4, 1.5168),
        (INF, 0.3, None),
        (INF, 0.5, 1.5168),
        (INF, 0.53, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US9588322B2/example-1")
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
lens = build(table, epd=epd, angle=44.955)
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

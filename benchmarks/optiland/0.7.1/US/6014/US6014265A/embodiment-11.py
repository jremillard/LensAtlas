"""Zoom lens, 6 elements, 23.2 to 87.3 mm, f/4.6 to 11.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7

POSITIONS = {  # entrance pupil diameter, d4, d7, d11, d13
    1: (5.04348, 0.55421, 2.13876, 9.56067, 4.49962),
    2: (6.16438, 6.77774, 7.28479, 4.75116, 17.76807),
    3: (7.5913, 15.8336, 12.01005, 1.48506, 39.59696),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 0.00019704, 1.768e-06, -2.4167e-08, -1.8315e-16),
    12: (-1.6076, -4.4969e-06, 1.1775e-06, -2.4335e-08, 8.7355e-11),
}  # fmt: skip


def rows(d4, d7, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-26.6265, 1.5, 1.84666),  # 1
        (-60.3264, 0.2589, None),
        (67.8623, 3.28, 1.48749),
        (-37.1229, d4, None),
        (12.422, 2.0932, 1.72825),  # 5
        (16.6622, 2.8917, None),
        (INF, d7, None),
        (-9.193, 1.4935, 1.80518),
        (-12.6836, 0.2, None),
        (22.9266, 5.4107, 1.48749),  # 10
        (-10.868, d11, None),
        (-9.8042, 1.5, 1.72916),
        (1636.6644, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US6014265A/embodiment-11")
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
lens = build(table, epd=epd, angle=37.43)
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

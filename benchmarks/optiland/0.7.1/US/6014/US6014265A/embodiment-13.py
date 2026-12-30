"""Zoom lens, 6 elements, 25.8 to 121.2 mm, f/4.6 to 10.5. Optiland 0.7.1.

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
    1: (5.6087, 0.49485, 1.46761, 11.26661, 4.83931),
    2: (8.34328, 8.81731, 7.40303, 5.43138, 23.1935),
    3: (11.5429, 17.2462, 12.00263, 1.90381, 59.95041),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.1473, 0.00018652, -7.8672e-08, 1.1264e-08, -8.38e-11),
    12: (-1.3386, 2.3993e-05, -2.1307e-07, -8.2513e-09, 7.0584e-12),
}  # fmt: skip


def rows(d4, d7, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-27.6313, 1.5, 1.84666),  # 1
        (-70.3169, 0.2942, None),
        (150.1397, 2.275, 1.48749),
        (-34.1618, d4, None),
        (13.6177, 1.9779, 1.72151),  # 5
        (20.9041, 5.0142, None),
        (INF, d7, None),
        (-9.9762, 1.2942, 1.80518),
        (-15.6923, 0.8147, None),
        (25.5479, 4.2347, 1.51823),  # 10
        (-11.364, d11, None),
        (-9.8169, 1.5, 1.6968),
        (1168.0658, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US6014265A/embodiment-13")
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
lens = build(table, epd=epd, angle=33.19)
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

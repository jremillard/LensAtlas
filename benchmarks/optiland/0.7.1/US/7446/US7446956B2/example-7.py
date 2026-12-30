"""Zoom lens, 7 elements, 4.81 to 16.5 mm, f/2.86 to 5.6. Optiland 0.7.1.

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
    1: (1.20248, 15.97893, 4.58818, 0.52496),
    2: (2.19998, 7.00128, 9.56564, 0.524987),
    3: (4.12497, 1.95069, 19.17128, 0.525123),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.85, 0.00015038, 7.2147e-06, -2.3269e-07, 3.9491e-09),
    3: (0.975, -4.715e-05, 0.0, 0.0, 0.0),
    6: (-0.4738, -6.1498e-05, 0.0, 0.0, 0.0),
    13: (1.3783, -0.00010951, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (62.0, 1.1, 1.8208),  # 1
        (4.7815, 2.65, None),
        (11.2971, 1.75, 1.9068),
        (29.0165, d4, None),
        (INF, 0.4, None),  # 5
        (6.4216, 1.6, 1.6935),
        (-5052.7279, 0.2, None),
        (6.7233, 1.7, 1.755),
        (-22.5427, 0.6, 1.90366),
        (4.0622, 0.85, None),  # 10
        (29.5119, 1.3, 1.48749),
        (-14.2888, d12, None),
        (12.2074, 1.7, 1.49782),
        (-447.5037, 3.2938, None),
        (INF, 0.5, 1.5168),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US7446956B2/example-7")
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

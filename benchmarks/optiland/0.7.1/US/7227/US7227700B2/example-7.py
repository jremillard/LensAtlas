"""Zoom lens, 8 elements, 4.82 to 13.8 mm, f/2.06 to 3.67. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7

POSITIONS = {  # entrance pupil diameter, from F/10, not given, d6, d14, d20
    1: (0.482007, 16.39079, 4.88456, 0.590171),
    2: (0.82001, 7.59768, 10.10337, 0.590249),
    3: (1.38001, 2.50928, 18.74991, 0.590398),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.4062, -0.00015312, -2.2164e-06, 1.1218e-07, -6.3707e-09),
    8: (-0.8048, -7.2591e-07, 3.1399e-07, -1.4353e-08, -2.7314e-09),
    9: (-6.4842, 0.0, 0.0, -1.1445e-07, 0.0),
}  # fmt: skip


def rows(d6, d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (19.6939, 1.7, 1.8061),  # 1
        (4.9596, 4.4, None),
        (-11.1711, 1.1, 1.497),
        (85.2333, 0.4, None),
        (22.5694, 2.0, 1.79504),  # 5
        (-40.6177, d6, None),
        (INF, 0.4, None),
        (7.3329, 2.8, 1.58332),
        (-30.8245, 0.5, None),
        (12.5402, 3.2, 1.65844),  # 10
        (-9.7058, 1.0, 1.85026),
        (5.2879, 1.0, None),
        (10.2204, 2.0, 1.497),
        (-21.6971, d14, None),
        (12.0, 2.1, 1.48749),  # 15
        (-161.0078, 1.1838, None),
        (INF, 1.56, 1.5168),
        (INF, 0.6736, None),
        (INF, 0.5, 1.5168),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US7227700B2/example-7")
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
lens = build(table, epd=epd, angle=39.23)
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

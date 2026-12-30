"""Zoom lens, 8 elements, 4.82 to 13.8 mm, f/2.68 to 4.68. Optiland 0.7.1.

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
    1: (0.481999, 16.38732, 6.53918, 0.590001),
    2: (0.819998, 7.59421, 11.75799, 0.590008),
    3: (1.38, 2.50581, 20.40453, 0.590022),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.794, 5.0072e-05, 4.0505e-07, -1.6178e-08, -8.3498e-10),
    8: (-0.5529, -5.9206e-05, -1.0147e-06, 1.2711e-07, -4.3646e-09),
}  # fmt: skip


def rows(d6, d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (29.4589, 1.7, 1.75039),  # 1
        (6.1061, 3.6, None),
        (-29.9473, 1.1, 1.497),
        (8.159, 1.3445, None),
        (11.6574, 2.0, 1.85026),  # 5
        (95.5803, d6, None),
        (INF, 0.4, None),
        (7.4179, 2.1, 1.58332),
        (-47.5145, 0.5, None),
        (9.5928, 2.5, 1.65844),  # 10
        (-11.8535, 0.8, 1.85026),
        (5.488, 0.8, None),
        (24.536, 1.7, 1.497),
        (-12.143, d14, None),
        (12.0, 2.1, 1.48749),  # 15
        (-161.0078, 1.1838, None),
        (INF, 1.52, 1.5168),
        (INF, 0.7, None),
        (INF, 0.5, 1.5168),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US7227700B2/example-4")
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
lens = build(table, epd=epd, angle=39.27)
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

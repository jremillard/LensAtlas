"""Zoom lens, 8 elements, 4.82 to 13.8 mm, f/2.03 to 3.58. Optiland 0.7.1.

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
    1: (0.482004, 16.37898, 5.12924, 0.590036),
    2: (0.820006, 7.58587, 10.34805, 0.590033),
    3: (1.38001, 2.49747, 18.99459, 0.590014),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.4264, -5.6229e-05, -2.466e-06, 1.5036e-07, -3.9882e-09),
    8: (-0.7851, 4.4134e-06, 3.929e-07, 6.8906e-09, -1.4821e-09),
    9: (-0.4516, 0.0, 0.0, -4.7932e-08, 0.0),
}  # fmt: skip


def rows(d6, d14, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (19.0104, 1.7, 1.8061),  # 1
        (5.4059, 4.0, None),
        (-14.7423, 1.1, 1.497),
        (12.4554, 0.874, None),
        (14.8187, 2.0, 1.85026),  # 5
        (-97.2782, d6, None),
        (INF, 0.4, None),
        (7.8398, 2.8, 1.58332),
        (-41.2748, 0.5, None),
        (10.7039, 3.2, 1.65844),  # 10
        (-10.3436, 1.0, 1.85026),
        (5.4652, 1.0, None),
        (11.5063, 2.0, 1.497),
        (-17.7898, d14, None),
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
    lens = Optic("US7227700B2/example-6")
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
lens = build(table, epd=epd, angle=39.385)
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

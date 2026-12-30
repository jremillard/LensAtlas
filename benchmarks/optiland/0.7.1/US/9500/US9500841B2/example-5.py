"""Zoom lens, 8 elements, 5.1 to 24.47 mm, f/3.4 to 6.52. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7

POSITIONS = {  # entrance pupil diameter, d6, d14, d16, d18
    1: (1.5, 22.17, 3.74, 3.05, 3.25),
    2: (1.9171, 11.44, 2.02, 17.22, 1.52),
    3: (3.75307, 1.0, 10.02, 20.93, 0.3),
}

ASPHERES = {  # surface: K, A4, A6
    1: (-1.042, 2.32644e-05, 0.0),
    2: (-1.02, 0.000126305, 0.0),
    5: (0.0, 0.000148852, 0.0),
    6: (0.0, 3.64996e-05, 0.0),
    8: (-1.444, 0.000311175, 1.58835e-07),
    9: (0.0, 0.000114588, -7.67453e-07),
    17: (0.0, -0.000572695, 0.0),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (-25.863, 0.77, 1.7432),  # 1
        (7.502, 1.95, None),
        (INF, 8.7, 1.883),
        (INF, 0.4, None),
        (-37.022, 1.33, 1.63493),  # 5
        (-15.121, d6, None),
        (INF, 0.3, None),
        (6.996, 2.73, 1.497),
        (-20.559, 0.1, None),
        (8.318, 2.4, 1.52249),  # 10
        (-22.894, 0.5, 1.883),
        (5.652, 0.7, None),
        (10.058, 1.36, 1.497),
        (889.586, d14, None),
        (19.572, 0.8, 1.52542),  # 15
        (9.077, d16, None),
        (17.377, 2.09, 1.52542),
        (-15.0, d18, None),
        (INF, 0.3, 1.51633),
        (INF, 0.5, None),  # 20
        (INF, 0.5, 1.51633),
        (INF, 0.37, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US9500841B2/example-5")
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
lens = build(table, epd=epd, angle=41.27)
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

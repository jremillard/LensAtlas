"""Zoom lens, 7 elements, 3.96 to 22.89 mm, f/2.44 to 6.64. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5

POSITIONS = {  # entrance pupil diameter, d4, d10, d12, d14
    1: (1.62295, 17.31, 1.5, 2.0, 4.03),
    2: (2.75765, 4.24, 8.95, 3.28, 2.85),
    3: (3.44729, 0.5, 18.26, 5.98, 0.1),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.741, 9.67976e-05, -6.98409e-06, 1.04787e-07, -5.4355e-10),
    2: (-0.741, 0.000551962, -1.61587e-05, -5.4985e-09, 0.0),
    3: (0.0, 0.000424502, 0.0, 0.0, 0.0),
    4: (-0.421, -6.01998e-05, 2.02543e-06, -1.93632e-07, 4.96129e-09),
    6: (-0.421, 0.000162187, -9.67061e-06, 1.03945e-06, 0.0),
    9: (0.5, -0.000351518, 0.000118876, 0.0, 0.0),
    10: (0.0, 0.000529905, 8.55582e-05, 5.19543e-06, 0.0),
    12: (0.0, 0.000618582, -1.1514e-06, 0.0, 0.0),
    14: (0.0, 0.000988417, -2.61011e-05, 6.83952e-07, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-61.884, 0.3, 1.7432),  # 1
        (5.098, 1.35, None),
        (10.332, 2.34, 1.63493),
        (88.836, d4, None),
        (INF, 0.1, None),  # 5
        (4.443, 2.0, 1.7432),
        (86.345, 0.3, 1.68893),
        (3.982, 0.5, None),
        (7.527, 1.8, 1.497),
        (-17.569, d10, None),  # 10
        (40.0, 0.5, 1.53071),
        (16.4, d12, None),
        (-30.0, 1.8, 1.53071),
        (-6.63, d14, None),
        (INF, 0.3, 1.51633),  # 15
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.37, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8427758B2/example-6")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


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
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[13:-1])
lens = build(table, epd=epd, angle=50.38)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[13:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[13:-1])
print(json.dumps(out))

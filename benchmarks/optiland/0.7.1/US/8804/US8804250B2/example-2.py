"""Zoom lens, 7 elements, 4.43 to 17.38 mm, f/1.86 to 5.19. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5

POSITIONS = {  # entrance pupil diameter, d4, d12, d18
    1: (2.38172, 18.2482, 4.7702, 0.539986),
    2: (2.58824, 7.3592, 10.1643, 0.539972),
    3: (3.34875, 1.9098, 20.755, 0.539985),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.6568, -3.6381e-05, -6.185e-07, -2.035e-08, -4.3774e-10),
    6: (0.0, -0.00014865, -2.8771e-06, 0.0, 0.0),
    7: (0.0, 8.833e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d12, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (825.2864, 1.05, 1.7905),  # 1
        (5.2606, 2.83, None),
        (10.7087, 1.7, 1.92286),
        (20.8277, d4, None),
        (INF, 0.4, None),  # 5
        (7.256, 2.15, 1.72903),
        (797.0205, 0.1, None),
        (7.8478, 2.2, 1.804),
        (-34.9091, 0.55, 2.001),
        (4.6586, 0.76, None),  # 10
        (18.65, 1.75, 1.603),
        (-18.6008, d12, None),
        (21.5853, 1.55, 1.618),
        (-35.7258, 2.3885, None),
        (INF, 0.21, 1.5168),  # 15
        (INF, 0.29, None),
        (INF, 0.5, 1.5168),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8804250B2/example-2")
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
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=42.7)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))

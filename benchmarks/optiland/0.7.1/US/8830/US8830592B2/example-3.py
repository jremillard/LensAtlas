"""Zoom lens, 14 elements, 16.48 to 29.1 mm, f/4.42 to 5.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14

POSITIONS = {  # entrance pupil diameter, d10, d24
    1: (3.72851, 22.83872, 38.291599),
    2: (4.54545, 7.47624, 50.877955),
    3: (4.95741, 1.57589, 59.413918),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (3.0103, 1.16908e-06, 4.58987e-10, 4.52741e-14, -7.38248e-16, 0.0),
    2: (-1.0638, -7.94597e-07, -5.98169e-09, 2.11786e-11, -5.51429e-14, 8.1892e-17),
    5: (-6.6064, 2.51241e-05, 2.20702e-08, 5.50134e-11, -1.42359e-13, -7.201e-16),
}  # fmt: skip


def rows(d10, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (82.7358, 3.0, 1.744429),  # 1
        (14.1379, 9.0, None),
        (75.579, 3.0, 1.5168),
        (40.0, 0.5, 1.55389),
        (83.8029, 6.0, None),  # 5
        (-77.5324, 2.0, 1.816),
        (17.4612, 6.5, 1.60342),
        (70.9358, 1.05, None),
        (34.6649, 5.0, 1.71736),
        (-214.0325, d10, None),  # 10
        (27.4177, 1.0, 1.788),
        (15.1887, 3.0, 1.49782),
        (-218.1559, 6.00001, None),
        (INF, 0.7, None),
        (23.2434, 2.8, 1.48749),  # 15
        (-45.2239, 4.627, None),
        (-39.0084, 8.0, 1.755),
        (114.1192, 2.0, None),
        (-94.3568, 1.0, 1.755),
        (26.8051, 5.0, 1.51823),  # 20
        (-18.1493, 0.1, None),
        (471.7364, 5.5, 1.49782),
        (-12.7396, 1.0, 1.83481),
        (-33.4851, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8830592B2/example-3")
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
lens = build(table, epd=epd, angle=53.2)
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

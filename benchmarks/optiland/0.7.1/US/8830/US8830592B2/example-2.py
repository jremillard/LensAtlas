"""Zoom lens, 14 elements, 16.48 to 29.1 mm, f/4.41 to 5.88. Optiland 0.7.1.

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
    1: (3.73696, 22.83854, 38.313134),
    2: (4.53686, 7.47382, 51.037431),
    3: (4.94898, 1.5726, 59.666937),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (11.7063, 2.52869e-07, 5.513e-10, 4.77913e-13, -3.07832e-16, -4.9549e-20),
    2: (-1.0947, -6.70196e-06, -1.78783e-08, -5.15142e-12, -4.83366e-14, 2.1367e-16),
    5: (-1.0, 2.5071e-05, 2.09871e-08, 1.63612e-10, -1.20936e-13, -1.7594e-15),
}  # fmt: skip


def rows(d10, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (120.0323, 3.0, 1.74443),  # 1
        (14.8111, 11.0, None),
        (320.0965, 3.0, 1.5168),
        (70.0, 1.0, 1.55389),
        (-993.8663, 4.5, None),  # 5
        (-56.5907, 2.0, 1.816),
        (17.0196, 7.0, 1.60342),
        (73.8459, 0.1, None),
        (32.476, 5.0, 1.71736),
        (-157.9244, d10, None),  # 10
        (23.8096, 1.0, 1.795),
        (15.6593, 3.0, 1.49782),
        (-1090.622, 6.00001, None),
        (INF, 0.7, None),
        (26.398, 2.5, 1.49782),  # 15
        (-79.3224, 4.6, None),
        (-39.5467, 8.0, 1.744),
        (-162.0229, 2.0, None),
        (-92.3426, 1.0, 1.755),
        (20.8016, 5.0, 1.51823),  # 20
        (-21.0542, 0.1, None),
        (-344.4872, 5.5, 1.49782),
        (-13.5094, 1.0, 1.83481),
        (-31.7192, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8830592B2/example-2")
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
lens = build(table, epd=epd, angle=53.27)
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

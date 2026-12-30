"""Zoom lens, 13 elements, 9.47 to 90.54 mm, f/2.88 to 5.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17

POSITIONS = {  # entrance pupil diameter, d5, d11, d21, d23
    1: (3.28819, 0.88, 19.84, 4.48, 3.71),
    2: (7.52263, 19.91, 5.65, 10.71, 13.87),
    3: (15.6915, 33.41, 0.35, 11.23, 20.47),
}

ASPHERES = {  # surface: K, A4
    12: (-0.850368, 1.36385e-05),
    13: (-10038.2, 4.51561e-06),
    18: (-3.72187, 4.33347e-05),
}  # fmt: skip


def rows(d5, d11, d21, d23):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (57.406, 1.38, 1.90366),  # 1
        (34.849, 4.71, 1.497),
        (337.524, 0.17, None),
        (38.962, 3.96, 1.59522),
        (347.617, d5, None),  # 5
        (25449.906, 0.79, 1.83481),
        (9.857, 4.7, None),
        (-25.748, 0.6, 1.59522),
        (27.61, 0.17, None),
        (18.412, 1.8, 1.95906),  # 10
        (52.779, d11, None),
        (13.033, 1.96, 1.76802),
        (-602.983, 0.42, None),
        (8.828, 2.16, 1.497),
        (39.399, 0.72, 1.69895),  # 15
        (7.024, 3.38, None),
        (INF, 5.44, None),
        (19.947, 2.55, 1.58313),
        (-14.028, 0.17, None),
        (-13.916, 0.6, 2.001),  # 20
        (-24.185, d21, None),
        (-25.187, 0.61, 1.497),
        (153.49, d23, None),
        (16.153, 3.56, 1.497),
        (127.84, 2.6, None),  # 25
        (INF, 2.93, 1.51633),
        (INF, 1.0, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US9880376B2/embodiment-2")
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
# From surface 25, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[24:-1])
lens = build(table, epd=epd, angle=40.5)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 25, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[24:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 25, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[24:-1])
print(json.dumps(out))

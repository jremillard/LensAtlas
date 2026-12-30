"""Zoom lens, 10 elements, 10.3 to 29.1 mm, f/3.64 to 5.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12

POSITIONS = {  # entrance pupil diameter, d6, d20
    1: (2.82967, 23.8068, 14.7252),
    2: (4.09389, 7.9033, 24.0734),
    3: (4.97436, 1.0085, 35.5235),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.387, 1.9235e-05, 1.45e-07, 1.3915e-09, 1.597e-12),
    14: (-0.8636, -3.4025e-05, 1.6024e-06, -2.10621e-07, 7.1555e-09),
    20: (-9.509, 0.0002456, 2.77e-06, -3.17e-08, 4.6515e-10),
}  # fmt: skip


def rows(d6, d20):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (25.1496, 1.8, 1.77377),  # 1
        (8.2125, 5.45, None),
        (196.3246, 0.8, 1.755),
        (27.6871, 1.3, None),
        (16.4584, 2.4, 1.84666),  # 5
        (32.8415, d6, None),
        (48.1525, 0.8, 1.8081),
        (29.9255, 1.9, 1.6516),
        (-48.2103, 3.5766, None),
        (9.6852, 1.95, 1.603),  # 10
        (25.9987, 1.0, None),
        (INF, 1.3, None),
        (-2813.1247, 0.8, 1.8208),
        (16.7458, 0.6, None),
        (INF, 1.15, None),  # 15
        (20.3251, 1.75, 1.497),
        (-90.6835, 0.8, 1.834),
        (17.5678, 0.45, None),
        (12.4017, 2.15, 1.6691),
        (-71.9576, d20, None),  # 20
        (INF, 1.0, 1.5168),
        (INF, 2.13, None),
        (INF, 1.87, 1.5168),
        (INF, 0.3, None),
        (INF, 0.7, 1.5168),  # 25
        (INF, 0.5, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8807854B2/embodiment-1")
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
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[19:-1])
lens = build(table, epd=epd, angle=39.495)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[19:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[19:-1])
print(json.dumps(out))

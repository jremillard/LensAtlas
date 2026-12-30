"""Zoom lens, 16 elements, 10.31 to 39.16 mm, f/2.4 to 3.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12

POSITIONS = {  # entrance pupil diameter, d5, d11, d26, d30, d32
    1: (4.29583, 0.85, 23.17, 1.82, 5.08, 3.01),
    2: (6.82883, 12.05, 7.01, 2.64, 7.94, 7.39),
    3: (10.1979, 26.34, 2.53, 1.82, 4.74, 15.95),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.397031, -2.96707e-05, 7.00951e-08, -2.29304e-09),
    14: (16.3357, 2.62704e-05, 2.77825e-07, -2.52376e-09),
    21: (-75.5889, 2.3238e-06, 2.61899e-07, -6.88004e-09),
}  # fmt: skip


def rows(d5, d11, d26, d30, d32):
    """Surfaces 1 to 34: radius, thickness, index."""
    return [
        (61.699, 1.29, 2.00069),  # 1
        (48.638, 2.22, 1.497),
        (115.615, 0.17, None),
        (39.55, 3.44, 1.497),
        (345.681, d5, None),  # 5
        (-530.324, 0.8, 2.0033),
        (12.541, 4.9, None),
        (-28.125, 0.68, 1.53775),
        (41.668, 0.29, None),
        (25.897, 2.27, 1.95906),  # 10
        (-1354.956, d11, None),
        (INF, 2.55, None),
        (14.421, 2.6, 1.883),
        (124.769, 3.35, None),
        (37.704, 0.6, 1.84666),  # 15
        (10.974, 0.3, None),
        (13.112, 2.88, 1.56907),
        (-24.623, 0.17, None),
        (-56.698, 0.75, 1.54814),
        (17.421, 0.81, None),  # 20
        (73.621, 1.49, 1.883),
        (71.695, 1.51, None),
        (16.259, 3.32, 1.56907),
        (-12.559, 0.34, None),
        (-11.758, 0.75, 1.7859),  # 25
        (-29.598, d26, None),
        (679.067, 0.6, 1.757),
        (21.577, 1.59, None),
        (46.498, 1.37, 1.90366),
        (-141.491, d30, None),  # 30
        (-174.01, 0.58, 1.69895),
        (711.809, d32, None),
        (INF, 3.8, 1.51633),
        (INF, 1.0, None),  # 34
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US9880376B2/embodiment-3")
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
# From surface 32, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[31:-1])
lens = build(table, epd=epd, angle=38.9)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 32, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[31:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 32, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[31:-1])
print(json.dumps(out))

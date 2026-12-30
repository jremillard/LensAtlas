"""Zoom lens, 11 elements, 1 to 2.61 mm, f/1.88 to 2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9

POSITIONS = {  # entrance pupil diameter, d8, d9, d18, d20, d22
    1: (0.531915, 3.1594, 0.7246, 0.2609, 0.7071, 0.6818),
    2: (0.683983, 1.6592, 0.3623, 0.5935, 1.1315, 0.669),
    3: (0.90625, 0.1739, 0.3623, 1.3865, 1.2724, 0.7472),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.4646, -0.00330393, -0.00147607, 0.000197268, 0.0),
    6: (0.0, 0.00147983, 0.00179167, -0.0015418, 0.000405243),
    10: (0.0, -0.014881, -0.000898425, 0.0022661, 0.0),
    11: (0.0, 0.020548, -0.00167993, 0.00270593, 0.0),
    20: (0.0, 0.0264926, -0.0143041, 0.0175362, -0.0126951),
}  # fmt: skip


def rows(d8, d9, d18, d20, d22):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (6.11606, 0.2029, 1.768015),  # 1
        (1.30728, 0.86957, None),
        (11.33976, 0.26812, 1.816),
        (48.35768, 0.31884, None),
        (-3.47555, 0.11594, 1.58913),  # 5
        (7.58217, 0.02899, None),
        (4.69385, 0.31159, 2.000694),
        (54.61369, d8, None),
        (INF, d9, None),
        (1.94079, 0.50725, 1.6935),  # 10
        (-5.91435, 0.02899, None),
        (3.05213, 0.3913, 1.497),
        (-4.30391, 0.08696, 1.58144),
        (1.43515, 0.35555, None),
        (4.26684, 0.08696, 1.80518),  # 15
        (1.9694, 0.47826, 1.497),
        (-2.30055, 0.0, None),
        (INF, d18, None),
        (-38.13994, 0.08696, 1.622625),
        (2.69111, d20, None),  # 20
        (4.3237, 0.57971, 1.618),
        (-4.40644, d22, None),
        (INF, 0.06812, 1.5168),
        (INF, 0.11783, None),
        (INF, 0.10145, 1.5168),  # 25
        (INF, 0.1855, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US11002948B2/example-4")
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
# From surface 22, the last one with power.
out["bf_1"] = focus(lens) + sum(thickness for _, thickness, _ in table[21:-1])
lens = build(table, epd=epd, angle=50.0)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[21:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[21:-1])
print(json.dumps(out))

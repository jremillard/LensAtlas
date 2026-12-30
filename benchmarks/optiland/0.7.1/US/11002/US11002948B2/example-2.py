"""Zoom lens, 11 elements, 1 to 2.61 mm, f/1.89 to 2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8

POSITIONS = {  # entrance pupil diameter, d7, d8, d17, d19, d21
    1: (0.529101, 3.3044, 0.5797, 0.2609, 0.6649, 0.6679),
    2: (0.686957, 1.6174, 0.3623, 0.61, 1.0559, 0.6338),
    3: (0.90625, 0.1739, 0.3623, 1.336, 1.3367, 0.6351),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.0124, 0.0263398, 0.00272615, 0.00105534, 0.000210649),
    5: (0.0, -0.00706347, -0.00013002, -0.000224125, 0.0),
    9: (0.0, -0.0142932, 0.000443497, 0.00141592, -2.65282e-05),
    10: (0.0, 0.0175793, 0.000581535, 0.00122734, 0.0),
    19: (0.0, 0.0291572, -0.0103727, 0.00302524, 0.0),
}  # fmt: skip


def rows(d7, d8, d17, d19, d21):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (6.2085, 0.2029, 1.7433),  # 1
        (1.3315, 1.2723, None),
        (-3.9249, 0.1159, 1.618),
        (-151.5807, 0.029, None),
        (6.196, 0.1159, 1.58913),  # 5
        (2.4255, 0.4348, 1.85026),
        (13.929, d7, None),
        (INF, d8, None),
        (1.9675, 0.4928, 1.6935),
        (-6.2356, 0.0399, None),  # 10
        (2.9348, 0.4348, 1.497),
        (-3.4019, 0.087, 1.58144),
        (1.4464, 0.3167, None),
        (4.3273, 0.087, 1.69895),
        (1.6424, 0.4783, 1.497),  # 15
        (-2.3695, 0.0, None),
        (INF, d17, None),
        (-149.2451, 0.087, 1.622625),
        (2.5464, d19, None),
        (4.6157, 0.5797, 1.618),  # 20
        (-4.1401, d21, None),
        (INF, 0.0681, 1.5168),
        (INF, 0.1178, None),
        (INF, 0.1014, 1.5168),
        (INF, 0.1855, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US11002948B2/example-2")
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
# From surface 21, the last one with power.
out["bf_1"] = focus(lens) + sum(thickness for _, thickness, _ in table[20:-1])
lens = build(table, epd=epd, angle=50.0)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 21, the last one with power.
out["bf_2"] = focus(lens) + sum(thickness for _, thickness, _ in table[20:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 21, the last one with power.
out["bf_3"] = focus(lens) + sum(thickness for _, thickness, _ in table[20:-1])
print(json.dumps(out))

"""Zoom lens, 10 elements, 1 to 3.37 mm, f/2.89 to 5.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9

POSITIONS = {  # entrance pupil diameter, d6, d16, d18, d20
    1: (0.346021, 1.90947, 0.07479, 0.27637, 1.11507),
    2: (0.428571, 1.03034, 0.13747, 0.40612, 1.43886),
    3: (0.574106, 0.04886, 0.49243, 0.33772, 2.70424),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.1855, 0.0062428, 0.0217041, 0.0),
    7: (0.0, -0.115156, -0.0671093, -0.133516),
    8: (0.0, 0.00443207, 0.0, 0.0),
    19: (0.0, -0.0242479, 0.0200563, 0.0942333),
}  # fmt: skip


def rows(d6, d16, d18, d20):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (3.0676, 0.0736, 1.8061),  # 1
        (0.866, 0.5399, None),
        (-3.5156, 0.0614, 1.72916),
        (7.1326, 0.0123, None),
        (2.0247, 0.1902, 1.80809),  # 5
        (13.135, d6, None),
        (0.9075, 0.2209, 1.59201),
        (-9.6052, 0.1411, None),
        (INF, 0.0123, None),
        (0.9301, 0.1902, 1.62299),  # 10
        (-4.1799, 0.0491, 1.801),
        (0.644, 0.0982, None),
        (4.9082, 0.0859, 1.58913),
        (-4.9775, 0.0307, None),
        (3.0676, 0.092, 1.58913),  # 15
        (-10.3052, d16, None),
        (-6.1353, 0.0491, 1.58913),
        (3.4411, d18, None),
        (2.4541, 0.1104, 1.62263),
        (5.4478, d20, None),  # 20
        (INF, 0.043, 1.5168),
        (INF, 0.092, None),
        (INF, 0.043, 1.5168),
        (INF, 0.0307, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US10551601B2/example-3")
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
lens = build(table, epd=epd, angle=44.0)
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

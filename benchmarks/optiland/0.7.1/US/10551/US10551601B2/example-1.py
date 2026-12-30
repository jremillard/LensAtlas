"""Zoom lens, 10 elements, 1 to 2.77 mm, f/3.39 to 5.96. Optiland 0.7.1.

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
    1: (0.294985, 1.85061, 0.4329, 0.47104, 0.38777),
    2: (0.368675, 0.91855, 0.40719, 0.70238, 0.69622),
    3: (0.464765, 0.13347, 0.34254, 1.28429, 1.4721),
}

ASPHERES = {  # surface: K, A4, A6
    2: (-0.4448, 0.0182699, 0.0451869),
    7: (-0.7748, 0.0423003, 0.0315591),
    8: (0.0, -0.00749496, 0.0),
    14: (0.0, 0.0727866, 0.0),
    19: (0.0, -0.00158968, 0.0135218),
}  # fmt: skip


def rows(d6, d16, d18, d20):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (2.7607, 0.0859, 1.8061),  # 1
        (0.7655, 0.5706, None),
        (-5.988, 0.0675, 1.58913),
        (7.5124, 0.0123, None),
        (1.7607, 0.2147, 1.80809),  # 5
        (5.0958, d6, None),
        (0.8712, 0.1718, 1.58913),
        (-7.6237, 0.0123, None),
        (INF, 0.135, None),
        (0.8747, 0.227, 1.52249),  # 10
        (-1.9759, 0.0491, 1.801),
        (0.6513, 0.0982, None),
        (4.908, 0.092, 1.58913),
        (-8.9252, 0.0307, None),
        (4.908, 0.135, 1.48749),  # 15
        (-2.165, d16, None),
        (6.135, 0.0613, 1.58913),
        (2.1027, d18, None),
        (3.0675, 0.1595, 1.58913),
        (8.9701, d20, None),  # 20
        (INF, 0.0429, 1.5168),
        (INF, 0.092, None),
        (INF, 0.0429, 1.5168),
        (INF, 0.0307, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US10551601B2/example-1")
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
lens = build(table, epd=epd, angle=43.1)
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

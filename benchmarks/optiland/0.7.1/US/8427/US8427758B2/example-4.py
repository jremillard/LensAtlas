"""Zoom lens, 7 elements, 3.98 to 23.02 mm, f/2.49 to 6.67. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5

POSITIONS = {  # entrance pupil diameter, d4, d10, d12, d14
    1: (1.59839, 16.12, 1.89, 2.0, 3.64),
    2: (2.69059, 4.29, 4.73, 7.26, 3.24),
    3: (3.45127, 0.5, 10.81, 10.9, 0.68),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.85469e-05, -7.75018e-06, 1.11878e-07, -4.81268e-10),
    2: (-0.742, 0.000477485, -1.4136e-05, -1.36444e-07, 0.0),
    3: (0.0, 0.000282573, 0.0, 0.0, 0.0),
    4: (0.0, -0.000103469, 4.44622e-06, -5.59528e-07, 1.38238e-08),
    6: (-0.387, 0.000199356, -8.98759e-06, 5.09602e-07, 0.0),
    9: (-1.004, -0.000943803, 5.55426e-05, 0.0, 0.0),
    10: (0.0, -0.000468722, 3.65876e-05, -1.55716e-06, 0.0),
    12: (0.0, 0.000798098, -2.02486e-05, 0.0, 0.0),
    14: (0.0, 0.00103338, -2.07608e-05, 6.17717e-07, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-2618.256, 0.3, 1.7432),  # 1
        (4.653, 1.36, None),
        (8.689, 2.27, 1.63493),
        (26.736, d4, None),
        (INF, 0.1, None),  # 5
        (4.425, 1.96, 1.7432),
        (22.645, 0.3, 1.68893),
        (3.903, 0.47, None),
        (6.532, 1.52, 1.497),
        (-11.296, d10, None),  # 10
        (30.0, 0.5, 1.53071),
        (8.343, d12, None),
        (-40.0, 1.7, 1.53071),
        (-6.63, d14, None),
        (INF, 0.3, 1.51633),  # 15
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.37, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8427758B2/example-4")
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
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[13:-1])
lens = build(table, epd=epd, angle=50.29)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[13:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[13:-1])
print(json.dumps(out))

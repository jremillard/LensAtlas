"""Zoom lens, 7 elements, 4.32 to 24.95 mm, f/2.57 to 6.59. Optiland 0.7.1.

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
    1: (1.68093, 17.75, 1.51, 2.3, 4.71),
    2: (3.00765, 4.06, 4.85, 5.43, 6.01),
    3: (3.78604, 0.5, 10.81, 11.49, 3.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 6.84901e-05, -8.33023e-06, 1.22648e-07, -6.728e-10),
    2: (-0.761, 0.000377706, -4.12051e-06, -3.43048e-07, 0.0),
    3: (0.0, 0.000352168, 0.0, 0.0, 0.0),
    4: (0.0, 2.30604e-05, 6.44907e-06, -6.85607e-07, 1.46814e-08),
    6: (-0.373, 0.000247927, -5.02956e-06, 9.20528e-07, 0.0),
    9: (-0.859, -0.000857863, 4.63418e-05, 0.0, 0.0),
    10: (0.0, -0.000274028, 1.38205e-05, 5.74087e-06, 0.0),
    12: (0.0, 0.000827027, -3.68947e-05, 0.0, 0.0),
    14: (0.0, 0.000145508, 2.20566e-06, 4.67234e-08, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (283.133, 0.45, 1.7432),  # 1
        (4.463, 1.3, None),
        (8.45, 2.0, 1.63493),
        (31.322, d4, None),
        (INF, 0.1, None),  # 5
        (4.583, 1.99, 1.7432),
        (35.623, 0.35, 1.68893),
        (3.996, 0.51, None),
        (5.959, 1.27, 1.497),
        (-13.883, d10, None),  # 10
        (-157.605, 0.5, 1.53071),
        (9.935, d12, None),
        (69.552, 1.8, 1.53071),
        (-10.363, d14, None),
        (INF, 0.3, 1.51633),  # 15
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.37, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8427758B2/example-1")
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
lens = build(table, epd=epd, angle=47.395)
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

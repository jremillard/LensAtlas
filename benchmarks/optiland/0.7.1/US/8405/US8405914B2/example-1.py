"""Zoom lens, 11 elements, 6.84 to 19.52 mm, f/4.01 to 5.59. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12

POSITIONS = {  # entrance pupil diameter, d6, d11, d14, d19, d21, d25
    1: (1.70574, 0.45, 5.017, 4.485, 3.269, 2.619, 1.811877),
    2: (2.46781, 2.426, 3.041, 2.599, 3.435, 4.339, 1.788452),
    3: (3.49195, 4.085, 1.382, 0.5, 3.0, 6.873, 1.808399),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, -0.000170736, -1.47541e-06, 1.55312e-07, -7.62058e-09, 0.0),
    6: (0.0, -2.11701e-06, 2.69375e-06, -4.41401e-08, -3.63105e-09, 0.0),
    15: (0.0, -0.000214515, 3.53922e-05, -5.45867e-06, 3.65419e-07, 0.0),
    16: (0.0, 0.000543332, 3.64851e-05, -6.48052e-06, 4.59435e-07, 0.0),
    20: (0.0, 0.000820665, -2.33247e-05, 6.62358e-06, 2.58481e-07, 0.0),
    21: (0.0, 0.00106019, -1.58835e-05, -5.54102e-07, 1.23587e-06, 0.0),
    22: (0.0, -0.00196443, 0.000198594, -2.04302e-05, 9.87164e-07, -1.45318e-08),
    23: (0.0, -0.00411467, 0.000307054, -2.69047e-05, 1.2121e-06, -1.73429e-08),
}  # fmt: skip


def rows(d6, d11, d14, d19, d21, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (INF, 0.6, 1.94595),  # 1
        (17.447, 1.08, None),
        (INF, 7.25, 1.84666),
        (INF, 0.2, None),
        (11.178, 2.49, 1.80139),  # 5
        (-18.709, d6, None),
        (-19.212, 0.5, 1.90366),
        (9.863, 0.9, None),
        (-26.012, 0.5, 1.72916),
        (5.918, 1.08, 1.94595),  # 10
        (14.138, d11, None),
        (INF, 0.94, None),
        (14.86, 0.9, 1.80518),
        (73.122, d14, None),
        (6.319, 1.43, 1.58332),  # 15
        (64.519, 0.89, None),
        (14.673, 0.55, 1.90366),
        (4.378, 2.48, 1.497),
        (-8.677, d19, None),
        (14.207, 0.95, 1.607),  # 20
        (5.404, d21, None),
        (9.74, 1.6, 1.53048),
        (11.682, 1.5, None),
        (INF, 1.2, 1.51633),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8405914B2/example-1")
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
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[22:-1])
lens = build(table, epd=epd, angle=29.7)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[22:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[22:-1])
print(json.dumps(out))

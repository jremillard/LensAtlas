"""Zoom lens, 5 elements, 4.789 to 13.117 mm, f/4.84 to 6.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7

POSITIONS = {  # entrance pupil diameter, d2, d6, d11
    1: (0.989872, 5.679, 0.3, 0.163),
    2: (1.41553, 1.813, 0.729, 3.576),
    3: (1.8868, 0.3, 1.51, 4.305),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, -0.00249491, -4.68477e-05, -8.19213e-05, -4.21206e-07, 0.0, 0.0),
    4: (0.0, -0.00789969, 0.000353362, -0.000192721, 2.11383e-05, 0.0, 0.0),
    5: (0.0, -0.0100241, -0.000925022, -0.000163782, -3.57058e-05, 0.0, 0.0),
    6: (0.0, 0.00078003, -0.00114129, -0.000110596, 2.09199e-05, 0.0, 0.0),
    8: (0.0, -0.0180962, -0.00177796, 0.00463273, -0.00172488, 0.0, 0.0),
    9: (0.0, -0.0153208, 0.00437149, -9.49467e-05, -8.66214e-05, 0.0, 0.0),
    10: (0.0, -0.00206397, -0.000383473, 6.96913e-05, -1.60985e-06, -1.4275e-07, -3.70481e-09),
    11: (0.0, -0.00236291, 1.1406e-05, -6.17666e-05, 1.10643e-05, -4.70765e-07, -5.73691e-09),
}  # fmt: skip


def rows(d2, d6, d11):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (20.8677, 0.8, 1.80076),  # 1
        (3.4718, d2, None),
        (3.3928, 1.1261, 1.53048),
        (5.4212, 1.3959, None),
        (2.5214, 1.7298, 1.53048),  # 5
        (-7.2378, d6, None),
        (INF, 0.4293, None),
        (-13.2758, 1.3837, 1.7985),
        (3.12, 2.9872, None),
        (7.467, 1.9582, 1.55389),  # 10
        (-16.9629, d11, None),
        (INF, 0.3, 1.5168),
        (INF, 0.5, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8472125B2/example-2")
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[10:-1])
lens = build(table, epd=epd, angle=39.11)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

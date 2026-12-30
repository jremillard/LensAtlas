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

POSITIONS = {  # entrance pupil diameter, d7, d8, d17, d19
    1: (0.529101, 3.1594, 0.7246, 0.2899, 0.7175),
    2: (0.678112, 1.5887, 0.3623, 0.524, 1.2069),
    3: (0.90625, 0.1739, 0.3623, 0.9707, 1.8327),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.9848, 0.0241026, 0.00315632, 0.000482834, 0.000415884),
    5: (0.0, 0.00451297, -0.000319642, 0.000191011, 0.0),
    9: (0.0, -0.0121253, 0.000919497, 2.78747e-05, 0.0),
    10: (0.0, 0.0278889, -0.0019814, 0.000540354, 0.0),
    16: (0.0, 0.0091425, 0.0101919, 0.0, 0.0),
    19: (0.0, 0.0302632, -0.0186433, 0.0249999, -0.0156436),
}  # fmt: skip


def rows(d7, d8, d17, d19):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (7.06231, 0.2029, 1.6935),  # 1
        (1.32964, 1.28986, None),
        (-4.09644, 0.13043, 1.603),
        (4.31132, 0.28986, 1.7433),
        (10.89757, 0.02899, None),  # 5
        (4.69537, 0.28986, 2.000694),
        (16.21999, d7, None),
        (INF, d8, None),
        (1.84139, 0.57971, 1.7433),
        (-5.51677, 0.04252, None),  # 10
        (6.14696, 0.33333, 1.497),
        (-6.19888, 0.10145, 1.737999),
        (1.56595, 0.40035, None),
        (2.18069, 0.10145, 1.737999),
        (1.57953, 0.52174, 1.497103),  # 15
        (-2.3018, 0.0, None),
        (INF, d17, None),
        (147.76268, 0.11594, 1.7433),
        (2.31904, d19, None),
        (4.86194, 0.50725, 1.72916),  # 20
        (-6.05784, 0.61419, None),
        (INF, 0.06812, 1.5168),
        (INF, 0.11783, None),
        (INF, 0.10145, 1.5168),
        (INF, 0.1855, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US11002948B2/example-1")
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

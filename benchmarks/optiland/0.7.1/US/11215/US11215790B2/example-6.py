"""Zoom lens, 12 elements, 1 to 3.353 mm, f/1.85 to 2.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10

POSITIONS = {  # entrance pupil diameter, d3, d9, d18, d20, d22
    1: (0.541973, 0.0459, 1.9704, 0.2358, 0.5277, 0.2535),
    2: (0.743995, 0.5102, 0.8173, 0.766, 0.75, 0.1168),
    3: (1.19054, 1.5361, 0.2755, 1.0747, 0.7653, 0.1833),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 0.0039922, -0.004414, 0.00059089, 0.0),
    5: (0.0, -0.005858, -0.017876, 0.041541, -0.079696),
    11: (0.0, -0.014027, 0.0086442, 0.0, 0.0),
    12: (0.0, 0.057779, 0.0077172, 0.0, 0.0),
    20: (0.0, 0.076285, -0.032205, -0.023999, 0.0),
    21: (0.0, 0.025897, 0.00061646, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d18, d20, d22):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (3.2901, 0.0882, 1.94595),  # 1
        (2.6402, 0.3916, 1.72916),
        (21.1939, d3, None),
        (15.4456, 0.0882, 1.77377),
        (0.9837, 0.5681, None),  # 5
        (-2.2701, 0.0552, 1.6968),
        (7.0401, 0.0165, None),
        (2.6497, 0.182, 2.00272),
        (14.405, d9, None),
        (INF, 0.1103, None),  # 10
        (1.5449, 0.342, 1.7433),
        (-28.5524, 0.2482, None),
        (1.6489, 0.0662, 1.78472),
        (1.2161, 0.1103, None),
        (2.5754, 0.0662, 1.84666),  # 15
        (1.1765, 0.4081, 1.59319),
        (-2.1185, 0.1324, None),
        (INF, d18, None),
        (11.1739, 0.0552, 1.58313),
        (1.4562, d20, None),  # 20
        (4.519, 0.342, 1.7725),
        (-4.4457, d22, None),
        (3.356, 0.0882, 1.62299),
        (2.857, 0.3329, None),
        (INF, 0.0518, 1.5168),  # 25
        (INF, 0.1448, None),
        (INF, 0.0772, 1.5168),
        (INF, 0.1412, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US11215790B2/example-6")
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
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[23:-1])
lens = build(table, epd=epd, angle=42.6767)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[23:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[23:-1])
print(json.dumps(out))

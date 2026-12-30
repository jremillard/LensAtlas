"""Zoom lens, 10 elements, 1 to 2.23 mm, f/1.85 to 2.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7

POSITIONS = {  # entrance pupil diameter, d6, d14, d17, d19
    1: (0.540541, 2.70737, 0.08955, 0.46196, 0.83986),
    2: (0.608333, 1.47742, 0.44531, 0.53835, 0.77842),
    3: (0.793594, 0.46339, 1.01706, 0.47206, 0.84998),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.138024, 0.0605393, -0.0161893, 0.0),
    2: (-0.5047, -0.116727, -0.0294793, 0.0154379, -0.0227592),
    3: (0.0, -0.0090641, -0.0632774, 0.0707144, 0.0),
    4: (0.0, -0.026098, -0.0423139, 0.08783, -0.0267685),
    8: (0.0, -0.0318339, 0.0030804, 0.00507463, -0.00324715),
    9: (0.0, 0.0426824, 0.00547004, 0.0, 0.0),
    17: (0.0, 0.0283947, 0.0297098, -0.0857895, 0.0),
    18: (0.0, 0.0150043, 0.0220033, -0.00959971, 0.0),
}  # fmt: skip


def rows(d6, d14, d17, d19):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (2.0842, 0.0895, 1.6968),  # 1
        (0.8578, 0.6965, None),
        (-3.2981, 0.0895, 1.59201),
        (67.1703, 0.0253, None),
        (2.3534, 0.2184, 1.92286),  # 5
        (3.8951, d6, None),
        (INF, 0.056, None),
        (1.4438, 0.4477, 1.7725),
        (-6.4742, 0.0728, None),
        (2.2805, 0.263, 1.49782),  # 10
        (-8.3399, 0.0672, 1.72825),
        (1.0551, 0.2864, None),
        (2.6228, 0.3685, 1.49782),
        (-1.967, d14, None),
        (5.1461, 0.1254, 1.83481),  # 15
        (7.0228, 0.0672, 1.7433),
        (1.3713, d17, None),
        (3.5373, 0.2988, 1.8208),
        (-7.3787, d19, None),
        (INF, 0.0526, 1.5168),  # 20
        (INF, 0.0168, None),
        (INF, 0.0784, 1.5168),
        (INF, 0.1567, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US10551601B2/example-7")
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
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[18:-1])
lens = build(table, epd=epd, angle=41.6)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[18:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[18:-1])
print(json.dumps(out))

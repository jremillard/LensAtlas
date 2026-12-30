"""Zoom lens, 11 elements, 1 to 3.354 mm, f/1.86 to 2.82. Optiland 0.7.1.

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
    1: (0.538396, 0.0477, 1.9831, 0.2116, 0.5934, 0.6042),
    2: (0.743151, 0.5288, 0.8163, 0.7499, 0.7659, 0.4874),
    3: (1.18901, 1.5595, 0.279, 1.0551, 0.7792, 0.5562),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -0.010277, -0.0013472, 0.0018041, 0.0),
    5: (0.0, -0.035627, -0.039762, -0.0028089, -0.10271),
    11: (0.0, -0.022811, 0.0026608, 0.0, 0.0),
    12: (0.0, 0.054839, 0.0016759, 0.0, 0.0),
    20: (0.0, 0.054875, -0.034, -0.006007, 0.0),
    21: (0.0, 0.016561, 0.0049596, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d18, d20, d22):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (3.3875, 0.0883, 1.94595),  # 1
        (2.5073, 0.3917, 1.804),
        (15.3256, d3, None),
        (10.4377, 0.0883, 1.77377),
        (0.9368, 0.5682, None),  # 5
        (-2.0103, 0.0552, 1.6968),
        (11.741, 0.0165, None),
        (2.8956, 0.182, 2.00272),
        (32.9378, d9, None),
        (INF, 0.1103, None),  # 10
        (1.428, 0.342, 1.7433),
        (-20.4848, 0.2482, None),
        (2.0754, 0.0662, 1.78472),
        (1.178, 0.1048, None),
        (2.0894, 0.0662, 1.84666),  # 15
        (1.1635, 0.4082, 1.59319),
        (-2.2213, 0.1324, None),
        (INF, d18, None),
        (11.8729, 0.0552, 1.58313),
        (1.4678, d20, None),  # 20
        (3.9352, 0.342, 1.7725),
        (-5.2116, d22, None),
        (INF, 0.0519, 1.5168),
        (INF, 0.1449, None),
        (INF, 0.0772, 1.5168),  # 25
        (INF, 0.141, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US11215790B2/example-1")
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
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[21:-1])
lens = build(table, epd=epd, angle=42.6685)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[21:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[21:-1])
print(json.dumps(out))

"""Zoom lens, 12 elements, 1 to 3.357 mm, f/1.88 to 2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10

POSITIONS = {  # entrance pupil diameter, d3, d9, d19, d21, d23
    1: (0.532153, 0.0554, 1.981, 0.0556, 0.7739, 0.469),
    2: (0.68722, 0.6688, 0.7145, 0.6865, 0.6288, 0.4585),
    3: (1.17004, 1.3615, 0.1602, 0.9392, 0.8907, 0.4521),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -0.017791, -0.046675, 0.072601, -0.11891),
    11: (0.0, -0.039866, -0.0021355, -0.0042878, 0.0),
    12: (0.0, 0.027811, 0.0044447, 0.0, 0.0),
    20: (0.0, 0.11539, 0.023824, 0.0, 0.0),
    21: (0.0, 0.13406, 0.04492, -0.0074216, 0.0),
    22: (0.0, -0.00056707, 0.0080669, 0.0020901, 0.0),
}  # fmt: skip


def rows(d3, d9, d19, d21, d23):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (3.2044, 0.0884, 1.94595),  # 1
        (2.3264, 0.4309, 1.816),
        (17.16, d3, None),
        (17.9136, 0.0884, 1.7433),
        (0.9625, 0.6022, None),  # 5
        (-2.2918, 0.0552, 1.6968),
        (7.6677, 0.0282, None),
        (2.6818, 0.1699, 2.00272),
        (12.6188, d9, None),
        (INF, 0.221, None),  # 10
        (1.3036, 0.3432, 1.72903),
        (-11.261, 0.0247, None),
        (1.3167, 0.2445, 1.497),
        (4.6476, 0.0442, 1.68893),
        (0.8709, 0.4486, None),  # 15
        (2.6037, 0.3315, 1.62299),
        (-1.1215, 0.0442, 1.85026),
        (-2.4302, 0.0, None),
        (INF, d19, None),
        (4.4199, 0.0552, 1.73077),  # 20
        (1.9088, d21, None),
        (1.9819, 0.2669, 1.77377),
        (5.137, d23, None),
        (INF, 0.0519, 1.5168),
        (INF, 0.0898, None),  # 25
        (INF, 0.0773, 1.5168),
        (INF, 0.141, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US11215790B2/example-5")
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
lens = build(table, epd=epd, angle=42.4317)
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

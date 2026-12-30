"""Zoom lens, 11 elements, 1 to 3.943 mm, f/1.87 to 2.85. Optiland 0.7.1.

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
    1: (0.535702, 0.0552, 1.874, 0.4644, 0.5109, 0.2363),
    2: (0.775084, 0.7859, 0.7295, 0.6498, 0.4708, 0.6697),
    3: (1.38205, 1.7626, 0.221, 1.0475, 0.1933, 1.2964),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 0.0019047, -0.0035909, 0.0031539, -0.001524),
    5: (-4.5417, 0.39833, -0.31316, 0.35521, -0.14261),
    11: (0.0, -0.013066, 0.006191, 0.0, 0.0),
    12: (0.0, 0.093778, -0.030825, 0.0, 0.0),
    17: (0.0, -0.030383, 0.055197, 0.5172, 0.0),
    19: (0.0, -0.056503, -0.13308, 0.14892, 0.0),
    20: (0.0, 0.022515, -0.2585, 0.19342, 0.0),
    21: (0.0, 0.058433, -0.14607, 0.045339, 0.0),
}  # fmt: skip


def rows(d3, d9, d18, d20, d22):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (3.6173, 0.1105, 1.94595),  # 1
        (2.7628, 0.4585, 1.755),
        (54.6358, d3, None),
        (38.9382, 0.0994, 1.85135),
        (1.1252, 0.5137, None),  # 5
        (-4.2898, 0.0773, 1.72916),
        (3.8889, 0.011, None),
        (2.1649, 0.2209, 1.94595),
        (9.5995, d9, None),
        (INF, 0.0552, None),  # 10
        (1.1867, 0.3701, 1.7433),
        (-7.3091, 0.1105, None),
        (2.7618, 0.2486, 1.48749),
        (-2.6936, 0.0552, 1.80518),
        (1.2031, 0.1657, None),  # 15
        (3.9463, 0.2541, 1.62263),
        (-5.2112, 0.0, None),
        (INF, d18, None),
        (2.0922, 0.3038, 1.6935),
        (-5.2062, d20, None),  # 20
        (-3.9412, 0.0773, 1.6968),
        (5.1429, d22, None),
        (INF, 0.0519, 1.5168),
        (INF, 0.05, None),
        (INF, 0.0773, 1.5168),  # 25
        (INF, 0.1, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US11215790B2/example-7")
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
lens = build(table, epd=epd, angle=43.3018)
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

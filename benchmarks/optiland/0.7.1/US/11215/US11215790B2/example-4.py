"""Zoom lens, 12 elements, 1 to 3.357 mm, f/1.89 to 2.89. Optiland 0.7.1.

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
    1: (0.529302, 0.0636, 1.9834, 0.0663, 0.8113, 0.4321),
    2: (0.682702, 0.677, 0.7169, 0.6972, 0.6662, 0.4216),
    3: (1.16303, 1.3697, 0.1626, 0.9499, 0.9281, 0.4152),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -0.025859, -0.056063, 0.077839, -0.13757),
    11: (0.0, -0.040586, 0.0026733, -0.0017504, 0.0),
    12: (0.0, 0.029516, 0.0065358, 0.0, 0.0),
    20: (0.0, 0.083482, -0.078078, 0.0, 0.0),
    21: (0.0, 0.098739, -0.055317, -0.058759, 0.0),
    22: (0.0, -0.006462, 0.014245, -0.0023396, 0.0),
}  # fmt: skip


def rows(d3, d9, d19, d21, d23):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (3.2141, 0.0884, 1.94595),  # 1
        (2.3453, 0.4309, 1.816),
        (17.3395, d3, None),
        (16.3087, 0.0884, 1.7433),
        (0.9531, 0.6022, None),  # 5
        (-1.8874, 0.0552, 1.6968),
        (57.6296, 0.0282, None),
        (3.4874, 0.1699, 2.00272),
        (111.2282, d9, None),
        (INF, 0.221, None),  # 10
        (1.3816, 0.3432, 1.72903),
        (-7.376, 0.0247, None),
        (1.4205, 0.2445, 1.497),
        (5.5815, 0.0442, 1.68893),
        (0.9507, 0.4486, None),  # 15
        (2.2113, 0.0442, 1.85026),
        (1.1215, 0.3315, 1.62299),
        (-3.5608, 0.0, None),
        (INF, d19, None),
        (5.0681, 0.0552, 1.73077),  # 20
        (2.0224, d21, None),
        (1.7141, 0.2669, 1.77377),
        (3.557, d23, None),
        (INF, 0.0519, 1.5168),
        (INF, 0.0898, None),  # 25
        (INF, 0.0773, 1.5168),
        (INF, 0.141, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US11215790B2/example-4")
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
lens = build(table, epd=epd, angle=42.6703)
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

"""Zoom lens, 12 elements, 18.57 to 53.65 mm, f/3.86 to 5.71. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17

POSITIONS = {  # entrance pupil diameter, d3, d9, d11, d22
    1: (4.81088, 0.2, 4.00268, 11.38347, 17.650112),
    2: (6.01996, 1.76658, 3.19861, 4.52189, 28.154072),
    3: (9.3958, 15.19035, 4.39731, 0.19742, 34.477406),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (-671200001.0, -0.000146479, -5.4484e-07, -2.43857e-08, -1.48292e-10),
}  # fmt: skip


def rows(d3, d9, d11, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (36.2988, 0.8, 1.846663),  # 1
        (22.93, 6.9961, 1.816),
        (114.2134, d3, None),
        (35.9155, 0.8, 1.910822),
        (10.5558, 7.1298, None),  # 5
        (-82.0417, 0.8, 1.743197),
        (20.5024, 0.2, None),
        (17.2134, 3.1607, 1.92286),
        (-4490.3075, d9, None),
        (-29.7462, 0.8, 1.806099),  # 10
        (-109.4759, d11, None),
        (-377.5996, 1.0745, 1.804199),
        (-63.0373, 0.2, None),
        (13.6966, 2.6756, 1.7725),
        (-24.3635, 0.8, 1.846663),  # 15
        (116.0533, 1.0643, None),
        (INF, 7.5048, None),
        (65996.0514, 2.4131, 1.65844),
        (-9.9097, 0.8, 1.883),
        (-696.0403, 5.3367, None),  # 20
        (28.8802, 2.0264, 1.680436),
        (93.8568, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US10663704B2/example-6")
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
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=38.88)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))

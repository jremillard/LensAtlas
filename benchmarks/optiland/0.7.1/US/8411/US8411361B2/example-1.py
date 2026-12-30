"""Zoom lens, 13 elements, 5.17 to 17.25 mm, f/3.79 to 4.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14

POSITIONS = {  # entrance pupil diameter, d8, d13, d19, d22, d29
    1: (1.36412, 0.8, 7.5424, 7.9283, 4.1114, 0.600458),
    2: (2.63183, 5.5036, 2.8387, 3.6819, 8.3578, 0.601969),
    3: (3.46386, 7.1424, 1.2, 1.0248, 11.0146, 0.606643),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (1.1186, -0.0001225, 2.48e-06, -1.0975e-07, 2.2767e-09),
    8: (-7.6722, -0.00017284, 3.8696e-06, -1.1935e-07, 2.2733e-09),
    10: (-8.587, 0.0041078, -0.00026754, 1.2906e-05, -1.1196e-07),
    15: (-9.926, 0.0019632, -8.5037e-05, 5.8409e-06, -2.3851e-07),
    20: (-3.4156, -9.4016e-05, 1.0613e-05, -7.4403e-07, 2.1518e-08),
}  # fmt: skip


def rows(d8, d13, d19, d22, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (53.1535, 0.85, 1.84666),  # 1
        (9.0578, 1.14, None),
        (13.4761, 1.81, 1.497),
        (28.2319, 0.83, None),
        (INF, 8.2, 1.83481),  # 5
        (INF, 0.2, None),
        (17.0331, 2.4, 1.76802),
        (-18.1329, d8, None),
        (-252.7177, 0.8, 1.83441),
        (6.1877, 1.17, None),  # 10
        (-9.5427, 0.8, 1.755),
        (10.0818, 1.32, 1.92286),
        (-96.4453, d13, None),
        (INF, 0.2, None),
        (8.6457, 1.45, 1.7433),  # 15
        (-21.2915, 0.2, None),
        (6.7323, 1.82, 1.58313),
        (-6.1296, 0.8, 1.883),
        (6.7554, d19, None),
        (12.9217, 3.0, 1.59201),  # 20
        (-5.7, 0.8, 1.84666),
        (-9.4333, d22, None),
        (23.5838, 2.23, 1.48749),
        (-6.7713, 1.2, 1.90366),
        (-177.2712, 0.6, None),  # 25
        (INF, 0.6, 1.54437),
        (INF, 1.5, None),
        (INF, 0.5, 1.51633),
        (INF, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8411361B2/example-1")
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
lens = build(table, epd=epd, angle=40.035)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=19.82)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=12.865)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))

"""Zoom lens, 11 elements, 5.03419 to 48.55042 mm, f/3.2977 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10

POSITIONS = {  # entrance pupil diameter, d4, d9, d16, d18
    1: (1.52658, 0.3, 15.14557, 2.11642, 4.78275),
    2: (3.01458, 9.29602, 8.09879, 11.81963, 3.68484),
    3: (8.09174, 18.91361, 1.64084, 15.40884, 3.0736),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-0.0016, 4.8016e-05, 6.5643e-08, -1.6999e-09, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 1.6697e-05, 1.9105e-08, -2.5483e-10, 3.2548e-13, -1.1168e-14, 0.0, 0.0),
    5: (0.0, -0.00013274, -1.9954e-07, 2.8731e-08, -3.0004e-10, 0.0, 0.0, 0.0),
    6: (0.0, 7.5628e-05, 2.3148e-06, 1.8601e-07, -1.3846e-08, 0.0, 0.0, 0.0),
    9: (0.0, -0.00037062, -7.3787e-06, 3.2905e-07, -9.5936e-10, -9.8133e-11, 0.0, 0.0),
    11: (0.0, -0.00039074, 0.00029145, -0.00011143, 2.0918e-05, -1.3487e-06, 0.0, 0.0),
    12: (0.0, 0.0013415, 0.00055785, -0.00025443, 6.0102e-05, -4.8454e-06, 0.0, 0.0),
    17: (0.0, -4.8233e-05, 1.2011e-06, 0.0, 0.0, 1.792e-11, 0.0, 0.0),
    18: (0.0, 0.0, 0.0, 0.0, 7.3081e-10, 0.0, 0.0, 2.055e-14),
}  # fmt: skip


def rows(d4, d9, d16, d18):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (32.4953, 4.0, 1.72916),  # 1
        (-31.4546, 0.15, 1.5254),
        (-28.3832, 0.1, 1.63387),
        (-168.2376, d4, None),
        (125.8195, 0.8, 1.85135),  # 5
        (6.5968, 2.7747, None),
        (-82.5733, 1.7176, 1.94595),
        (-13.4813, 0.7, 1.7432),
        (58.9657, d9, None),
        (INF, 0.0, None),  # 10
        (4.6143, 2.4971, 1.59201),
        (-33.5712, 0.101, None),
        (7.9668, 1.4475, 1.497),
        (-16.13, 0.2, 1.63419),
        (-20.6364, 0.42, 1.62004),  # 15
        (3.4484, d16, None),
        (22.6755, 2.3694, 1.53071),
        (-13.121, d18, None),
        (INF, 0.4, 1.51633),
        (INF, 0.5, None),  # 20
        (INF, 0.5, 1.51633),
        (INF, 0.2682, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8149522B2/example-4")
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
lens = build(table, epd=epd, angle=39.6)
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

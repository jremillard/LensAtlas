"""Zoom lens, 7 elements, 5.1 to 24.51 mm, f/3.54 to 7.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7

POSITIONS = {  # entrance pupil diameter, d6, d12, d14
    1: (1.44068, 11.34, 0.98, 3.92),
    2: (1.64394, 6.48, 15.55, 1.44),
    3: (3.48649, 0.35, 33.25, 0.4),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -0.000239012, 1.88729e-05, -2.01759e-07),
    2: (-1.805, -0.000595052, 2.97371e-05, 7.28981e-08),
    5: (0.0, -6.36678e-06, 1.87173e-05, 1.3976e-07),
    6: (0.0, 2.45735e-05, 1.46922e-05, 3.86559e-07),
    8: (0.0, -0.00016246, -7.89415e-07, 0.0),
    9: (0.0, 0.000391294, 0.0, 0.0),
    14: (0.0, 0.000741995, -2.35232e-06, 0.0),
    15: (0.0, -0.000686825, 1.90452e-05, 0.0),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (-16.43, 1.07, 1.73077),  # 1
        (9.46, 1.79, None),
        (INF, 7.0, 1.883),
        (INF, 0.3, None),
        (28.785, 1.76, 1.92286),  # 5
        (-515.445, d6, None),
        (INF, 0.7, None),
        (6.37, 2.35, 1.4971),
        (-50.186, 0.11, None),
        (5.991, 3.06, 1.55332),  # 10
        (23.958, 0.39, 1.79379),
        (3.829, d12, None),
        (13.268, 2.84, 1.4971),
        (-9.095, d14, None),
        (-20.0, 0.61, 1.5311),  # 15
        (-20.0, 0.35, None),
        (INF, 0.3, 1.51633),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.37, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8587876B2/example-9")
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
lens = build(table, epd=epd, angle=39.575)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
print(json.dumps(out))

"""Zoom lens, 12 elements, 4.63 to 135 mm, f/3.61 to 10. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14

POSITIONS = {  # entrance pupil diameter, d5, d11, d18, d20, d23
    1: (1.28255, 0.71, 17.58, 0.68, 1.67, 7.81),
    2: (3.72613, 13.37, 4.98, 4.2, 2.25, 15.48),
    3: (13.5, 26.18, 0.45, 9.95, 22.89, 0.98),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (1.08383, -0.000360033, 2.52054e-05, -9.60692e-07, 4.5879e-07),
    13: (0.0, 0.000473779, 6.00253e-05, -5.23633e-06, 8.15817e-07),
    17: (0.0, 0.00121522, 0.000154155, -1.94984e-05, 2.18702e-06),
    18: (-8.00316, -0.000277078, 0.000104005, -5.06667e-06, 8.14801e-07),
}  # fmt: skip


def rows(d5, d11, d18, d20, d23):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (40.634, 0.8, 1.90798),  # 1
        (23.816, 3.0, 1.497),
        (285.98, 0.1, None),
        (26.539, 2.2, 1.713),
        (156.038, d5, None),  # 5
        (3702.482, 0.42, 1.883),
        (5.554, 2.91, None),
        (-19.501, 0.4, 1.804),
        (29.379, 0.1, None),
        (11.616, 1.29, 1.95906),  # 10
        (47.059, d11, None),
        (8.677, 1.3, 1.62263),
        (-21.504, 1.65, None),
        (INF, 0.75, None),
        (15.701, 0.5, 1.90798),  # 15
        (7.501, 0.44, None),
        (-85.397, 1.4, 1.55332),
        (-9.707, d18, None),
        (-122.836, 0.4, 1.883),
        (23.859, d20, None),  # 20
        (15.838, 2.8, 1.7725),
        (-27.112, 0.5, 1.95906),
        (-81.077, d23, None),
        (INF, 0.8, 1.51633),
        (INF, 1.33, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US9453990B2/example-1")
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
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=10.61)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))

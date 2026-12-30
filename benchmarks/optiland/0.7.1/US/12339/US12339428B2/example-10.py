"""Zoom lens, 19 elements, 24.726 to 116.003 mm, f/3.66 to 5.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14

POSITIONS = {  # entrance pupil diameter, d5, d13, d21, d27, d30, d34
    1: (6.75462, 1.5, 17.00636, 9.28353, 2.84012, 7.97989, 11.705935),
    2: (11.0873, 23.91054, 9.20443, 3.49337, 1.14718, 15.46299, 19.237903),
    3: (16.974, 40.85381, 4.57783, 1.15783, 1.49326, 17.45245, 28.619442),
    4: (19.8975, 47.19819, 1.5, 0.3, 3.00287, 16.80067, 36.512438),
}

ASPHERES = {  # surface: K, A4, A6, A8
    27: (0.0, 4.39579e-05, -4.15837e-09, 6.65149e-10),
    30: (0.0, -2.71688e-06, 1.79186e-08, -3.84607e-10),
}  # fmt: skip


def rows(d5, d13, d21, d27, d30, d34):
    """Surfaces 1 to 34: radius, thickness, index."""
    return [
        (200.0, 2.0, 1.84666),  # 1
        (108.2337, 4.6568, 1.48749),
        (1133.5711, 0.1, None),
        (68.7807, 5.7029, 1.48749),
        (816.519, d5, None),  # 5
        (102.0974, 1.2, 1.816),
        (17.6075, 4.976, None),
        (-59.3363, 1.1, 1.659368),
        (81.2225, 0.1, None),
        (29.1388, 3.9898, 1.84666),  # 10
        (-107.811, 0.8213, None),
        (-38.46, 1.0, 1.816),
        (157.0586, d13, None),
        (INF, 2.0, None),
        (41.9442, 2.5619, 1.90265),  # 15
        (552.5411, 0.5, None),
        (41.0223, 0.9, 2.001),
        (23.07, 4.02, 1.57957),
        (-69.7834, 1.5452, None),
        (-27.7457, 1.0, 1.95375),  # 20
        (-68.0384, d21, None),
        (33.5256, 5.946, 1.816),
        (-23.9703, 1.0, 1.85026),
        (-83.2531, 0.1, None),
        (30.5301, 1.1, 1.85026),  # 25
        (14.881, 10.3852, 1.48749),
        (-119.0936, d27, None),
        (81.389, 3.7144, 1.84666),
        (-48.0181, 1.0, 1.83481),
        (23.7254, d30, None),  # 30
        (-24.5058, 1.4, 1.816),
        (-48.4638, 0.1, None),
        (142.4943, 3.2707, 1.68376),
        (-160.0, d34, None),  # 34
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US12339428B2/example-10")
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
lens = build(table, epd=epd, angle=42.4342)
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
epd, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))

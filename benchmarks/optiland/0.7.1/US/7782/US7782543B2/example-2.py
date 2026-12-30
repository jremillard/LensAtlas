"""Zoom lens, 11 elements, 5.12 to 8.98 mm, f/3.5 to 3.93. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14

POSITIONS = {  # entrance pupil diameter, d5, d11, d18, d21
    1: (1.46286, 0.75, 16.78, 6.47, 6.34),
    2: (4.58772, 15.61, 3.93, 7.75, 12.79),
    3: (10.6279, 23.99, 0.67, 18.76, 7.75),
    4: (9.09922, 22.79, 1.21, 14.97, 10.3),
    5: (2.28499, 6.22, 9.63, 6.62, 9.24),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 0.0, 0.0, -2.71167e-08, 2.91406e-10),
    7: (-1.29019, 0.000902395, 1.36547e-05, -1.79305e-08, 0.0),
    12: (-1.65091, 1.15345e-05, 4.9035e-06, -5.77855e-07, 2.46059e-08),
    19: (-8.33205, 0.000253126, -1.28096e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d18, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (56.442, 1.2, 1.84666),  # 1
        (30.613, 4.5, 1.48749),
        (-145.984, 0.2, None),
        (24.934, 2.8, 1.6968),
        (69.079, d5, None),  # 5
        (55.305, 1.55, 1.84862),
        (5.338, 3.4, None),
        (-12.484, 0.6, 1.7725),
        (54.683, 0.2, None),
        (16.904, 1.5, 1.92286),  # 10
        (-95.759, d11, None),
        (9.832, 1.8, 1.76753),
        (-125.855, 1.0, None),
        (INF, 1.5, None),
        (16.189, 0.7, 1.94595),  # 15
        (8.072, 0.58, None),
        (48.328, 1.6, 1.48749),
        (-13.136, d18, None),
        (15.762, 2.5, 1.58313),
        (-23.313, 0.6, 1.84666),  # 20
        (-76.868, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US7782543B2/example-2")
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
lens = build(table, epd=epd, angle=10.49)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=3.79)
out["ih_3"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
lens = build(table, epd=epd, angle=4.74)
out["ih_4"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_5"] = focal_length(lens)
out["bf_5"] = focus(lens)
lens = build(table, epd=epd, angle=23.35)
out["ih_5"] = chief_ray_height(lens)
print(json.dumps(out))

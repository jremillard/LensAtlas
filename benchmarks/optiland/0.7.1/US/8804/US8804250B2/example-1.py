"""Zoom lens, 7 elements, 4.43 to 17.38 mm, f/1.84 to 5.33. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5

POSITIONS = {  # entrance pupil diameter, d4, d12, d18
    1: (2.40761, 17.2842, 4.8625, 0.540082),
    2: (2.54335, 7.0376, 10.5948, 0.540102),
    3: (3.26079, 1.9096, 21.8493, 0.540637),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.5477, -0.000216581, -4.09263e-06, 7.89283e-09, -2.25386e-09),
    6: (0.0, -0.000165945, -3.47161e-06, 0.0, 0.0),
    7: (0.0, 7.2181e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d12, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-300.3441, 1.05, 1.7905),  # 1
        (5.0794, 2.8, None),
        (11.0779, 1.7, 1.92286),
        (23.8854, d4, None),
        (INF, 0.4, None),  # 5
        (7.087, 2.15, 1.72903),
        (214.4751, 0.1, None),
        (8.0391, 2.2, 1.804),
        (-33.8524, 0.55, 2.001),
        (4.6586, 0.76, None),  # 10
        (16.3728, 1.75, 1.603),
        (-18.8771, d12, None),
        (19.3251, 1.55, 1.618),
        (-44.4565, 2.5373, None),
        (INF, 0.21, 1.5168),  # 15
        (INF, 0.29, None),
        (INF, 0.5, 1.5168),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8804250B2/example-1")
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
lens = build(table, epd=epd, angle=42.68)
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

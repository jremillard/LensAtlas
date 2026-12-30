"""Zoom lens, 7 elements, 4.75 to 16.623 mm, f/2.89 to 5.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5

POSITIONS = {  # entrance pupil diameter, d4, d11, d13, d15
    1: (1.64102, 14.1997, 2.7689, 4.7002, 0.899802),
    2: (2.24686, 5.9266, 8.8727, 3.9733, 0.875128),
    3: (2.82094, 1.356, 18.9116, 2.4331, 0.897705),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.12925, 0.000548369, 7.72611e-06, -2.64321e-07, -3.19936e-08, 2.34491e-09, -3.96504e-11),
    3: (0.0, 0.0001068, 4.43655e-06, -4.86355e-07, 8.76126e-09, 4.36507e-10, -1.15222e-11),
    6: (-0.197189, -0.000266278, -1.92462e-05, 3.71578e-06, -3.91119e-07, 0.0, 0.0),
    12: (0.0, -0.000162384, -1.51084e-05, -1.23048e-06, 0.0, 0.0, 0.0),
    13: (0.0, 0.000115749, -2.32409e-05, -1.12886e-06, 8.83729e-09, 1.6335e-10, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (33.66439, 1.0, 1.9),  # 1
        (5.40084, 1.8811, None),
        (10.4455, 1.6, 2.14),
        (19.1389, d4, None),
        (INF, 0.35, None),  # 5
        (4.30187, 2.1, 1.80359),
        (9.00636, 0.4, 1.80518),
        (3.8022, 0.4769, None),
        (16.87118, 1.1441, 1.7725),
        (-5.82973, 0.4, 1.84666),  # 10
        (-14.99537, d11, None),
        (34.991, 1.52, 1.66547),
        (-18.48471, d13, None),
        (INF, 0.78, 1.5168),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US7593166B2/example-i-lens-table-2")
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
lens = build(table, epd=epd, angle=38.201)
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

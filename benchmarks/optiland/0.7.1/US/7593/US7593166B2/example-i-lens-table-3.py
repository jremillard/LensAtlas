"""Zoom lens, 7 elements, 4.75 to 16.624 mm, f/2.9 to 5.94. Optiland 0.7.1.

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
    1: (1.64037, 13.1785, 2.7747, 4.2234, 0.894467),
    2: (2.25803, 5.364, 8.4785, 3.8641, 0.879736),
    3: (2.7975, 1.356, 18.7823, 2.4331, 0.895189),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-2.60017, 0.00231962, -6.70717e-05, 2.62973e-06, -8.18318e-08, 1.83415e-09, -1.36123e-11),
    3: (0.0, 0.0001087, -1.15403e-05, 3.63218e-07, -2.68257e-09, -1.42622e-10, 6.50563e-12),
    6: (-0.22179, -0.000286349, -5.5119e-06, 2.0761e-06, -3.28456e-07, 0.0, 0.0),
    12: (0.0, 7.26731e-05, -1.1544e-05, 3.00446e-07, 0.0, 0.0, 0.0),
    13: (0.0, 0.000425659, -4.10944e-05, 2.53331e-06, -1.01328e-07, 1.92831e-09, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (28.53091, 1.0, 1.9),  # 1
        (4.88442, 1.4359, None),
        (8.12534, 1.6, 2.14),
        (14.08892, d4, None),
        (INF, 0.35, None),  # 5
        (4.66101, 2.1, 1.883),
        (-24.62172, 0.4, 1.80518),
        (3.94896, 0.4769, None),
        (17.06923, 0.4, 1.847),
        (15.11005, 1.1441, 1.62),  # 10
        (-13.33749, d11, None),
        (17.5458, 1.52, 1.68863),
        (-32.20915, d13, None),
        (INF, 0.78, 1.5168),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US7593166B2/example-i-lens-table-3")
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
lens = build(table, epd=epd, angle=38.1962)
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

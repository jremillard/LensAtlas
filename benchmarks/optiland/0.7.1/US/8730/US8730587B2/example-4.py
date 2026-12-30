"""Zoom lens, 13 elements, 3.998 to 45.875 mm, f/1.84 to 2.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13

POSITIONS = {  # entrance pupil diameter, d5, d12, d17, d22
    1: (2.17052, 0.7, 32.484, 16.30236, 2.73164),
    2: (6.11777, 20.57107, 12.62172, 10.74618, 8.24682),
    3: (16.0667, 31.58374, 1.60026, 5.55462, 13.47938),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -0.00044787, 7.3678e-06, -4.4682e-08),
    9: (0.0, -0.00071046, 8.7428e-06, -1.1765e-07),
    14: (0.0, -8.2921e-05, 6.5431e-08, 0.0),
    15: (0.0, 7.9777e-05, 0.0, 0.0),
    23: (0.0, -0.00048081, 8.0925e-06, 1.095e-07),
    24: (0.0, 2.9366e-05, 5.2804e-06, 1.969e-07),
}  # fmt: skip


def rows(d5, d12, d17, d22):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (57.4312, 1.1, 1.84666),  # 1
        (34.2144, 8.9948, 1.48749),
        (642.8284, 0.15, None),
        (33.1748, 5.1517, 1.72916),
        (95.8748, d5, None),  # 5
        (400.0, 1.1, 1.72916),
        (7.0807, 4.2788, None),
        (43.0, 1.1, 1.53368),
        (17.1612, 1.6669, None),
        (-15.8946, 0.85, 1.59282),  # 10
        (265.2395, 2.2, 1.94595),
        (-29.1259, d12, None),
        (INF, 0.7, None),
        (13.481, 3.2, 1.53368),
        (-18.6665, 0.15, None),  # 15
        (181.9738, 0.7, 1.84666),
        (20.3665, d17, None),
        (20.6599, 3.4, 1.72342),
        (-33.9741, 0.15, None),
        (16.2761, 3.8, 1.58313),  # 20
        (-16.2761, 0.7, 1.80518),
        (15.819, d22, None),
        (-100.0, 1.6, 1.53368),
        (-13.807, 2.7, None),
        (INF, 1.0, 1.51633),  # 25
        (INF, 0.3, None),
        (INF, 0.7, 1.51633),
        (INF, 0.5309, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8730587B2/example-4")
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
lens = build(table, epd=epd, angle=38.5)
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

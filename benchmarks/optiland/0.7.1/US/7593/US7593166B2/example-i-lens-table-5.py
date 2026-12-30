"""Zoom lens, 7 elements, 4.75 to 16.624 mm, f/2.88 to 5.8. Optiland 0.7.1.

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
    1: (1.6465, 13.6977, 2.7747, 4.4073, 0.891883),
    2: (2.29003, 5.5507, 8.1782, 4.0264, 0.887092),
    3: (2.86544, 1.356, 18.3203, 2.4331, 0.892199),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-2.48292, 0.00200953, -3.30942e-05, 1.24549e-06, -5.4188e-08, 1.67552e-09, -1.85749e-11),
    3: (0.0, 0.0001087, -2.7907e-06, -1.43493e-07, 7.79042e-09, -1.15456e-10, 1.05334e-12),
    6: (-0.217125, -0.000275317, -4.74567e-07, -6.21732e-07, 1.78573e-08, 0.0, 0.0),
    12: (0.0, -0.000215884, -1.2625e-05, 1.61643e-07, 0.0, 0.0, 0.0),
    13: (0.0, 1.57166e-05, -4.52204e-05, 3.51251e-06, -1.85418e-07, 4.11986e-09, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (16.96803, 1.0, 2.0114),  # 1
        (5.1439, 1.983, None),
        (8.48818, 1.6, 2.14),
        (12.11534, d4, None),
        (INF, 0.35, None),  # 5
        (4.6705, 2.1, 1.883),
        (-24.62172, 0.4, 1.80518),
        (3.94896, 0.4769, None),
        (19.35685, 0.4, 1.847),
        (17.99911, 1.1441, 1.70182),  # 10
        (-14.69344, d11, None),
        (19.7252, 1.52, 1.68863),
        (-42.18457, d13, None),
        (INF, 0.78, 1.5168),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US7593166B2/example-i-lens-table-5")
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
lens = build(table, epd=epd, angle=38.1872)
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

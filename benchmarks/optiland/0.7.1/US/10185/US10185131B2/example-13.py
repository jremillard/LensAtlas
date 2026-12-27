"""US10185131B2/example-13: zoom lens, 6 elements, 14.5 to 36.25 mm, f/3.9 to 6.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12
    1: (14.5, 3.9, 41.905, 19.34, 12.97, 2.0),
    2: (23.03, 4.8, None, 7.5, 11.64, 8.72),
    3: (36.25, 6.2, None, 0.78, 9.2, 20.73),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 3.16538e-06, 0.0, 0.0),
    2: (0.0, -1.23207e-05, 1.18638e-07, -1.2e-09),
    5: (0.0, -5.96405e-05, -3.71724e-07, 0.0),
    6: (0.0, -4.0713e-06, -1.06665e-07, -3.99991e-09),
    10: (0.0, -1.86001e-05, 0.0, 0.0),
    11: (-50.0, -4.34806e-04, -4.8673e-07, 7.5967e-09),
    12: (0.0, -3.5147e-04, 1.30497e-06, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 14: radius, thickness, (index, Abbe number)."""
    return [
        (611.551, 1.0, (1.76802, 49.24)),  # 1
        (13.1, 6.59, None),
        (17.0, 2.0, (2.00069, 25.46)),
        (23.343, d4, None),
        (15.056, 5.08, (1.55332, 71.68)),  # 5
        (219.586, 0.92, None),
        (INF, 0.7, None),  # 7: stop
        (24.013, 0.8, (1.90366, 31.32)),
        (10.356, 4.96, (1.59201, 67.02)),
        (-32.348, d10, None),  # 10
        (139.17, 3.07, (1.61881, 63.85)),
        (19.706, d12, None),
        (INF, 3.5, (1.51633, 64.14)),
        (INF, 2.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10185131B2/example-13")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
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
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

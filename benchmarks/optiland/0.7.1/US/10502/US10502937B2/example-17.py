"""US10502937B2/example-17: zoom lens, 13 elements, 4.25 to 62.45 mm, f/1.7 to 2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d17, d19, d29
    1: (4.25, 1.7, 41.49, 0.6, 43.88, 13.84, 1.7, 7.06, 0.007381),
    2: (16.29, 2.25, None, 28.03, 16.45, 7.79, 5.25, 9.56, 0.00611),
    3: (62.45, 2.9, None, 43.33, 1.15, 1.37, 15.09, 6.14, -0.001523),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, 2.59538e-05, 1.24894e-06, -4.30344e-08, 5.20431e-10, -2.97226e-12),
    9: (0.0, -5.09126e-05, 3.60788e-07, -1.1527e-08, 5.81889e-11, 0.0),
    13: (0.0, -1.98329e-05, 2.65626e-08, 0.0, 0.0, 0.0),
    14: (0.0, 4.2936e-05, 3.62189e-08, 0.0, 0.0, 0.0),
    18: (0.0, 3.66944e-05, 0.0, 0.0, 0.0, 0.0),
    19: (0.0, 3.18078e-05, 0.0, 0.0, 0.0, 0.0),
    20: (0.0, 7.66172e-05, -3.23939e-07, 0.0, 0.0, 0.0),
    21: (0.0, 2.75164e-04, -1.0954e-07, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d17, d19, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (112.583, 1.6, (2.001, 29.13)),  # 1
        (42.537, 9.27, (1.5725, 57.74)),
        (2639.872, 0.25, None),
        (47.965, 6.42, (1.7725, 49.6)),
        (574.373, d5, None),  # 5
        (134.598, 1.0, (1.7725, 49.6)),
        (9.8, 8.29, None),
        (-19.261, 1.0, (1.75501, 51.16)),
        (23.427, 0.5, None),
        (39.761, 4.0, (2.001, 29.13)),  # 10
        (-38.266, d11, None),
        (INF, d12, None),  # 12: stop
        (15.262, 5.68, (1.7645, 49.09)),
        (-124.392, 1.59, None),
        (28.88, 1.0, (1.85025, 30.05)),  # 15
        (9.83, 4.4, (1.43875, 94.66)),
        (-26.249, d17, None),
        (1170.605, 1.0, (1.53071, 55.69)),
        (13.196, d19, None),
        (22.608, 4.15, (1.53071, 55.69)),  # 20
        (-44.164, 0.48, None),
        (-33.947, 1.0, (1.78472, 25.68)),
        (8.0, 5.1, (1.8919, 37.13)),
        (-22.991, 1.41, None),
        (INF, 1.66, (1.51633, 64.14)),  # 25
        (INF, 1.1, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.4, None),
        (INF, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10502937B2/example-17")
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

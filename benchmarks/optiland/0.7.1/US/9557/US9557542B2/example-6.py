"""US9557542B2/example-6: zoom lens, 13 elements, 14.55 to 58.07 mm, f/3.58 to 6.42. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d6, d14, d22, d26
    1: (14.55, 3.58, 42.3105, 0.5, 17.97, 4.64, 6.84),
    2: (20.14, 4.16, None, 1.23, 11.72, 4.76, 9.8),
    3: (28.6, 4.47, None, 5.43, 8.27, 4.63, 11.62),
    4: (40.23, 5.3, None, 6.85, 4.55, 4.39, 16.32),
    5: (58.07, 6.42, None, 8.53, 1.5, 3.96, 22.94),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -3.12345e-04, 3.84824e-06, -1.14847e-08, -1.17069e-10),
    10: (0.0, -2.89644e-04, 4.66501e-06, -1.46745e-08, -7.72838e-11),
    14: (0.0, -4.73007e-05, -5.26587e-07, 0.0, 0.0),
    16: (-0.65, 6.77236e-05, 3.86735e-07, 1.27396e-08, 0.0),
    17: (0.0, 1.16967e-04, -6.12108e-07, 0.0, 0.0),
    21: (0.0, -1.41517e-04, -6.05812e-08, 2.63013e-08, 0.0),
    22: (0.0, 2.73725e-04, -1.77222e-07, 5.7379e-08, 0.0),
    25: (0.0, 1.42863e-04, -1.54957e-06, 2.13922e-08, 0.0),
    26: (0.0, -3.96541e-05, -5e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d14, d22, d26):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (60.232, 1.1, (2.00069, 25.46)),  # 1
        (34.969, 0.1, None),
        (34.887, 4.32, (1.497, 81.61)),
        (158.502, 0.1, None),
        (20.371, 4.58, (1.72916, 54.68)),  # 5
        (80.0, d6, None),
        (102.726, 0.9, (1.91082, 35.25)),
        (10.686, 5.01, None),
        (-1913.798, 0.8, (1.85135, 40.1)),
        (51.268, 0.53, None),  # 10
        (-138.324, 2.34, (1.95906, 17.47)),
        (-20.522, 0.68, None),
        (-17.122, 0.8, (1.85135, 40.1)),
        (-42.609, d14, None),
        (INF, 1.0, None),  # 15: stop
        (7.747, 3.19, (1.58313, 59.38)),
        (-84.156, 0.1, None),
        (20.586, 1.75, (1.497, 81.61)),
        (-51.172, 0.81, (1.883, 40.76)),
        (7.424, 0.68, None),  # 20
        (9.251, 6.19, (1.497, 81.61)),
        (-9.712, d22, None),
        (-18.929, 0.8, (1.741, 52.64)),
        (19.581, 0.5, None),
        (47.775, 1.13, (1.52542, 55.78)),  # 25
        (75.252, d26, None),
        (INF, 2.66, (1.51633, 64.14)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9557542B2/example-6")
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

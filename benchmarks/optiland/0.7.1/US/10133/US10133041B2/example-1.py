"""US10133041B2/example-1: zoom lens, 13 elements, 4.79 to 139.06 mm, f/1.2 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d14, d22, d24
    1: (4.79, 1.2, 34.92, 0.5, 22.77, 10.23, 6.58),
    2: (23.99, 2.8, None, 15.48, 7.79, 2.95, 13.85),
    3: (139.06, 4.5, None, 22.02, 1.25, 15.8, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    8: (0.0, 7.34169e-04, -3.04967e-05, 5.7557e-07, -4.09462e-09, -1.80017e-12, -3.28721e-14),
    9: (0.178, 7.01733e-04, -4.97451e-07, -7.7446e-07, -1.54181e-08, 5.91867e-10, 3.15094e-11),
    16: (-1.506, 1.28348e-05, 9.9035e-08, 1.47915e-10, -7.94545e-12, 6.29618e-14, 0.0),
    17: (4.047, 6.91809e-05, -9.47337e-08, 6.68213e-10, -6.66817e-12, 4.292e-14, 0.0),
    23: (0.424, -1.40443e-04, -1.15485e-06, 1.53732e-08, -7.80184e-10, 6.11828e-12, 0.0),
    24: (-0.418, 4.84814e-05, -2.12615e-08, -1.51684e-08, -3.89414e-11, 2.85947e-12, 0.0),
}  # fmt: skip


def rows(d7, d14, d22, d24):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (71.419, 1.4, (1.85478, 24.8)),  # 1
        (36.381, 7.06, (1.55032, 75.5)),
        (-672.762, 0.15, None),
        (39.7, 3.97, (1.497, 81.61)),
        (156.534, 0.15, None),  # 5
        (24.143, 4.07, (1.59282, 68.62)),
        (66.624, d7, None),
        (-281.509, 0.8, (1.85075, 40.16)),
        (6.138, 3.01, None),
        (-11.515, 0.5, (1.883, 40.76)),  # 10
        (39.674, 0.2, None),
        (16.558, 2.0, (1.95906, 17.47)),
        (-29.462, 0.6, (1.883, 40.76)),
        (208.972, d14, None),
        (INF, 0.7, None),  # 15: stop
        (15.025, 5.73, (1.80476, 40.87)),
        (-42.613, 0.64, None),
        (34.742, 0.8, (2.001, 29.13)),
        (10.672, 7.04, (1.497, 81.61)),
        (-19.187, 0.5, None),  # 20
        (INF, 0.6, (2.001, 29.13)),
        (19.262, d22, None),
        (11.339, 5.9, (1.4965, 81.53)),
        (-19.06, d24, None),
        (INF, 2.1, (1.51633, 64.14)),  # 25
        (INF, 2.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10133041B2/example-1")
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

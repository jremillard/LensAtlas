"""US10185131B2/example-12: zoom lens, 7 elements, 14.07 to 36.2 mm, f/3.63 to 5.78. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d12, d14
    1: (14.07, 3.63, 41.525, 16.06, 15.45, 2.17),
    2: (16.45, 4.6, None, 11.04, 16.41, 2.55),
    3: (36.2, 5.78, None, 0.7, 12.39, 20.23),
}

ASPHERES = {  # surface: K, A4, A6
    4: (0.0, 8.47912e-06, -1.12132e-07),
    7: (0.0, -3.30283e-05, -9.72677e-07),
    8: (0.225, 8.11974e-05, -3.81815e-07),
    12: (0.0, 2.93225e-05, 3.85869e-08),
    13: (0.0, -2.03079e-04, -1.12783e-06),
    14: (0.0, -1.27285e-04, 0.0),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (27.094, 0.9, (1.83481, 42.71)),  # 1
        (11.068, 6.31, None),
        (99.417, 0.8, (1.6935, 53.21)),
        (26.511, 0.3, None),
        (14.608, 2.06, (1.84666, 23.78)),  # 5
        (23.879, d6, None),
        (16.593, 2.35, (1.7432, 49.34)),
        (-87.839, 1.0, None),
        (INF, 1.0, None),  # 9: stop
        (-145.11, 0.5, (1.90366, 31.32)),  # 10
        (14.609, 6.0, (1.497, 81.61)),
        (-10.567, d12, None),
        (-18.965, 1.0, (1.497, 81.61)),
        (76.293, d14, None),
        (INF, 2.6, (1.51633, 64.14)),  # 15
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10185131B2/example-12")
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

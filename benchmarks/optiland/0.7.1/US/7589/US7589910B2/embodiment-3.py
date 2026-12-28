"""US7589910B2/embodiment-3: zoom lens, 11 elements, 5.21 to 14.99 mm, f/2.59 to 4.54. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d7, d17, d19, d21; F/4 is assumed, no result depends on it
    1: (5.21, 2.59, 43.25, 20.728, 3.666, 3.876, 0.599605),
    2: (8.84, 4.0, None, 7.873, 7.944, 4.489, 0.600216),
    3: (14.99, 4.54, 17.54, 1.828, 18.091, 2.828, 0.600123),
}

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (0.0, -1.39387e-04, -7.80179e-07, -6.87645e-09, -1.52963e-10, -3.38847e-12, 2.20046e-14, 8.85391e-16, -1.29685e-17),
    9: (0.0, -1.06101e-04, 2.72443e-07, -1.08617e-07, 2.33258e-09, 0.0, 0.0, 0.0, 0.0),
    17: (0.0, 1.38067e-04, 2.21574e-05, -4.54215e-06, 2.25263e-07, 0.0, 0.0, 0.0, 0.0),
    19: (0.0, 7.83132e-05, -7.56154e-06, 1.72007e-07, -1.73437e-09, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d17, d19, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (24.836, 1.6, (1.7331, 48.89)),  # 1
        (9.152, 3.92, None),
        (-291.648, 0.9, (1.7725, 49.6)),
        (11.095, 3.78, None),
        (19.286, 3.48, (1.801, 34.97)),  # 5
        (-35.278, 0.8, (1.757, 47.82)),
        (200.518, d7, None),
        (INF, 1.0, None),  # 8: stop
        (8.011, 1.66, (1.79952, 42.22)),
        (28.538, 0.59, None),  # 10
        (8.349, 1.38, (1.7725, 49.6)),
        (56.832, 0.54, (1.801, 34.97)),
        (4.0, 2.03, (1.48749, 70.24)),
        (5.976, 0.44, None),
        (12.402, 0.5, (1.68893, 31.07)),  # 15
        (6.376, 1.85, (1.43875, 94.94)),
        (-48.301, d17, None),
        (12.225, 2.77, (1.43875, 94.94)),
        (-120.579, d19, None),
        (INF, 1.24, (1.5168, 64.2)),  # 20
        (INF, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7589910B2/embodiment-3")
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

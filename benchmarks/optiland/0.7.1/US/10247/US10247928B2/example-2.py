"""US10247928B2/example-2: zoom lens, 11 elements, 3.26 to 12.19 mm, f/1.87 to 3.79. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d8, d17, d19
    1: (3.26, 1.87, 46.34, 27.79, 2.2, 2.2),
    2: (7.82, 2.81, None, 9.29, 5.78, 6.12),
    3: (18.91, 4.27, None, 2.4, 9.02, 20.77),
    4: (5.05, 2.24, None, 16.65, 3.58, 3.92),
    5: (12.19, 3.79, None, 5.08, 7.3, 11.91),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 5.69289e-05, 2.67169e-06, -3.76448e-08, 2.78016e-10),
    4: (0.0, -1.39228e-04, 3.17797e-06, -5.57783e-08, 0.0),
    10: (0.0, -1.21431e-04, -8.17976e-07, -8.6699e-09, -1.56315e-10),
    11: (0.0, 1.03028e-04, -1.22739e-06, 0.0, 0.0),
    20: (0.0, 2.25035e-04, -9.59716e-06, 1.01254e-07, 0.0),
    21: (0.0, 7.88355e-04, -2.98951e-05, 4.42555e-07, 0.0),
}  # fmt: skip


def rows(d8, d17, d19):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (21.237, 1.0, (1.90366, 31.32)),  # 1
        (9.656, 2.18, None),
        (20.483, 1.2, (1.7432, 49.34)),
        (8.242, 5.61, None),
        (-11.774, 0.8, (1.58313, 59.38)),  # 5
        (-27.643, 0.1, None),
        (50.637, 1.86, (1.94595, 17.98)),
        (-61.381, d8, None),
        (INF, 0.1, None),  # 9: stop
        (9.52, 4.14, (1.7432, 49.34)),  # 10
        (-34.38, 0.15, None),
        (9.383, 2.64, (1.59282, 68.63)),
        (-76.181, 0.01, (1.56384, 60.67)),
        (-76.181, 0.5, (1.85478, 24.8)),
        (5.652, 1.48, None),  # 15
        (-85.942, 0.94, (1.83481, 42.71)),
        (-18.65, d17, None),
        (-22.438, 0.5, (1.84666, 23.78)),
        (569.643, d19, None),
        (11.154, 2.53, (1.8061, 40.92)),  # 20
        (-25.792, 1.0, None),
        (INF, 1.32, (1.51633, 64.14)),
        (INF, 0.84, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.18, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10247928B2/example-2")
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

"""US7589910B2/embodiment-1: zoom lens, 11 elements, 5.2 to 15 mm, f/2.66 to 4.67. Optiland 0.7.1.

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
    1: (5.2, 2.66, 43.26, 21.349, 3.669, 4.009, 0.600023),
    2: (8.83, 4.0, None, 7.868, 7.448, 4.883, 0.600235),
    3: (15.0, 4.67, 17.51, 1.825, 17.837, 2.771, 0.600069),
}

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (0.0, -1.28414e-04, -6.57446e-07, -6.30308e-09, -1.72874e-10, -2.57252e-12, 2.1391e-14, 7.39915e-16, -1.13603e-17),
    9: (0.0, -7.05273e-05, 5.04003e-07, -6.78678e-08, 1.47308e-09, 0.0, 0.0, 0.0, 0.0),
    17: (0.0, 4.43634e-05, 1.20686e-05, -4.69301e-06, 1.28473e-07, 0.0, 0.0, 0.0, 0.0),
    19: (0.0, 6.54212e-05, -8.10291e-06, 1.9832e-09, -2.19065e-09, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d17, d19, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (24.422, 1.6, (1.7331, 48.89)),  # 1
        (9.225, 4.11, None),
        (-180.153, 1.2, (1.7725, 49.6)),
        (11.584, 4.1, None),
        (20.498, 3.55, (1.801, 34.97)),  # 5
        (-34.36, 1.0, (1.757, 47.82)),
        (232.236, d7, None),
        (INF, 1.0, None),  # 8: stop
        (8.821, 1.56, (1.7725, 49.6)),
        (22.899, 0.1, None),  # 10
        (7.072, 1.45, (1.8044, 39.59)),
        (11.355, 0.7, (1.801, 34.97)),
        (3.897, 2.25, (1.48749, 70.24)),
        (6.572, 0.33, None),
        (11.142, 0.6, (1.7495, 35.28)),  # 15
        (4.205, 2.13, (1.497, 81.54)),
        (-100.0, d17, None),
        (12.952, 2.5, (1.43875, 94.94)),
        (-153.191, d19, None),
        (INF, 1.24, (1.5168, 64.2)),  # 20
        (INF, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7589910B2/embodiment-1")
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

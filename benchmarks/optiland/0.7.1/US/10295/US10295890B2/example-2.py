"""US10295890B2/example-2: zoom lens, 18 elements, 22.77 to 39.97 mm, f/2.1 to 2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 2050.0
STOP = 18

POSITIONS = {  # focal length, F-number, d10, d12, d15, d17, d28, d32
    1: (22.77, 2.1, 32.15, 2.53, 4.77, 43.25, 2.0, 6.92),
    2: (39.97, 2.4, 8.34, 19.45, 13.36, 5.8, 15.15, 29.52),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 5.01208e-06, -3.99825e-09, 5.43485e-12, -6.44043e-15, 5.55687e-18, -2.76239e-21, 5.91806e-25),
    3: (0.0, -3.51212e-06, 7.77602e-10, -6.43592e-13, -1.42976e-16, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d10, d12, d15, d17, d28, d32):
    """Surfaces 1 to 37: radius, thickness, (index, Abbe number)."""
    return [
        (255.02, 3.0, (1.516, 64.1)),  # 1
        (55.77, 10.3, None),
        (45.37, 3.0, (1.773, 49.6)),
        (32.88, 12.15, None),
        (-319.16, 2.1, (1.497, 81.5)),  # 5
        (65.97, 10.31, None),
        (-47.03, 2.28, (1.497, 81.5)),
        (275.87, 2.0, None),
        (175.41, 8.16, (1.694, 50.8)),
        (-72.12, d10, None),  # 10
        (94.46, 5.55, (1.678, 55.3)),
        (-148.49, d12, None),
        (54.66, 6.07, (1.717, 29.5)),
        (-173.05, 1.85, (1.805, 25.5)),
        (117.44, d15, None),  # 15
        (-526.52, 1.6, (1.717, 47.9)),
        (49.97, d17, None),
        (INF, 6.64, None),  # 18: stop
        (-38.83, 1.6, (1.606, 43.7)),
        (-542.98, 0.75, None),  # 20
        (104.57, 5.21, (1.808, 22.8)),
        (-63.0, 4.53, None),
        (-198.98, 1.8, (1.855, 24.8)),
        (57.28, 7.0, (1.516, 64.1)),
        (-62.74, 1.0, None),  # 25
        (802.63, 8.31, (1.607, 56.8)),
        (-30.76, 1.9, (1.855, 24.8)),
        (-114.89, d28, None),
        (146.0, 7.93, (1.439, 94.7)),
        (-51.65, 2.23, None),  # 30
        (-48.32, 2.1, (1.673, 38.2)),
        (-68.84, d32, None),
        (71.08, 4.85, (1.946, 18)),
        (164.91, 4.5, None),
        (INF, 38.7, (1.516, 64)),  # 35
        (INF, 19.5, (1.841, 25)),
        (INF, 9.78, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US10295890B2/example-2")
    lens.surfaces.add(index=0, thickness=distance)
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, distance=OBJECT_DISTANCE)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 34, the last one with power.
    out[f"bf_{position}"] = paraxial_focus(build(table, focal / f_number)) + (
        sum(thickness for _, thickness, _ in table[33:-1])
    )
print(json.dumps(out))

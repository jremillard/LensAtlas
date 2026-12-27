"""US10502937B2/example-16: zoom lens, 12 elements, 4.25 to 62.42 mm, f/1.63 to 3.57. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d13, d18, d20
    1: (4.25, 1.63, 42.195, 0.6, 42.26, 12.99, 1.88, 8.34),
    2: (16.28, 2.7, None, 24.32, 18.55, 4.0, 5.49, 13.71),
    3: (62.42, 3.57, None, 41.59, 1.27, 1.2, 12.74, 9.26),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 3.18725e-05, -3.12895e-07, 8.06106e-10),
    9: (0.0, -8.07435e-05, -1.88676e-07, 1.16509e-09),
    14: (0.0, -1.69703e-05, 0.0, 0.0),
    15: (0.0, 2.65035e-05, 0.0, 0.0),
    19: (0.0, 6.59515e-05, 0.0, 0.0),
    20: (0.0, 7.16179e-05, 0.0, 0.0),
    21: (0.0, 4.66141e-05, 8.70629e-07, 0.0),
    22: (0.0, 3.82979e-04, -2.0649e-06, 0.0),
}  # fmt: skip


def rows(d5, d12, d13, d18, d20):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (75.298, 1.6, (2.001, 29.13)),  # 1
        (39.492, 9.65, (1.58313, 59.38)),
        (322.982, 0.25, None),
        (43.084, 6.45, (1.72916, 54.68)),
        (212.979, d5, None),  # 5
        (187.214, 1.0, (1.7725, 49.6)),
        (9.461, 6.1, None),
        (-24.055, 0.8, (1.861, 37.1)),
        (16.962, 2.37, None),
        (67.86, 1.0, (1.8515, 40.78)),  # 10
        (17.627, 5.3, (2.001, 29.13)),
        (-36.112, d12, None),
        (INF, d13, None),  # 13: stop
        (16.763, 4.4, (1.7432, 49.34)),
        (-62.938, 5.0, None),  # 15
        (36.776, 1.0, (1.85478, 24.8)),
        (8.799, 4.4, (1.497, 81.54)),
        (-33.85, d18, None),
        (-35.0, 1.0, (1.53071, 55.69)),
        (18.994, d20, None),  # 20
        (10.78, 5.0, (1.53071, 55.69)),
        (-22.176, 1.9, None),
        (INF, 1.66, (1.51633, 64.14)),
        (INF, 1.1, None),
        (INF, 0.5, (1.51633, 64.14)),  # 25
        (INF, 0.4, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10502937B2/example-16")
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

"""US12259534B2/example-3: zoom lens, 18 elements, 72.1 to 194 mm, f/2.89 to 2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d14, d17, d25, d28, d32
    1: (72.1, 2.89, 16.7, 1.0, 11.47, 12.05, 12.17, 14.88, 16.67, 14.23),
    2: (135.0, 2.89, 9.1, 45.78, 8.33, 18.97, 5.26, 7.07, 17.84, 24.02),
    3: (194.0, 2.91, 6.36, 62.02, 3.88, 23.08, 1.14, 1.1, 22.76, 29.52),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    13: (0.0, -8.76146e-07, 5.67123e-10, 1.84872e-13, 0.0, 0.0),
    31: (0.0, 1.18552e-05, 1.25785e-08, 3.61618e-12, 1.46291e-14, 7.879e-17),
}  # fmt: skip


def rows(d5, d11, d14, d17, d25, d28, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (103.053, 7.52, (1.497, 81.5)),  # 1
        (725.524, 0.2, None),
        (112.009, 1.8, (1.6134, 44.3)),
        (52.969, 12.5, (1.43875, 94.7)),
        (INF, d5, None),  # 5
        (INF, 1.08, None),
        (-2555.714, 1.4, (1.59282, 68.6)),
        (68.931, 4.02, None),
        (-82.201, 1.3, (1.76385, 48.5)),
        (48.635, 4.99, (1.85478, 24.8)),  # 10
        (406.572, d11, None),
        (INF, 0.3, None),  # 12: stop
        (55.885, 6.56, (1.497, 81.5)),
        (-109.609, d14, None),
        (-36.129, 1.0, (1.60342, 38)),  # 15
        (63.489, 4.84, (1.738, 32.3)),
        (-77.556, d17, None),
        (179.554, 1.0, (2.0509, 26.9)),
        (54.696, 6.07, (1.497, 81.5)),
        (-65.807, 0.15, None),  # 20
        (102.171, 5.62, (1.497, 81.5)),
        (-55.362, 1.0, (2.0509, 26.9)),
        (-87.7, 0.15, None),
        (57.524, 4.17, (1.883, 40.8)),
        (554.215, d25, None),  # 25
        (144.214, 2.88, (1.66565, 35.6)),
        (-251.12, 1.0, (1.6968, 55.5)),
        (28.677, d28, None),
        (-445.944, 6.31, (1.85478, 24.8)),
        (-41.161, 3.64, None),  # 30
        (-22.92, 1.9, (1.801, 35)),
        (-70.502, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12259534B2/example-3")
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

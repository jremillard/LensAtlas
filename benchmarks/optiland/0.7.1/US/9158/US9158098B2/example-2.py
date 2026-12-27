"""US9158098B2/example-2: zoom lens, 11 elements, 4.55 to 130.99 mm, f/3.08 to 6.91. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d6, d12, d18, d20, d22
    1: (4.55, 3.08, 41.55, 0.34, 17.28, 2.26, 3.27, 7.41),
    2: (24.41, 5.15, None, 15.18, 4.89, 11.22, 5.17, 4.69),
    3: (130.99, 6.91, None, 26.33, 0.5, 7.33, 19.85, 1.4),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 4.22776e-04, -5.36808e-05, 4.37478e-06, -1.06838e-07),
    10: (0.0, 3.22877e-04, -5.49769e-05, 4.74077e-06, -1.21176e-07),
    14: (0.0, -1.41008e-04, -1.53643e-05, 2.73442e-07, 3.23009e-09),
    15: (0.0, 5.45234e-04, -1.85978e-05, 6.4669e-07, 3.43566e-09),
    21: (0.0, -3.24708e-04, 8.45115e-06, -1.60315e-07, 5.05996e-09),
    22: (0.0, -1.62401e-04, 7.9628e-06, -1.93649e-07, 5.85825e-09),
}  # fmt: skip


def rows(d6, d12, d18, d20, d22):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (54.79, 1.0, (1.883, 40.76)),  # 1
        (21.924, 0.1, None),
        (22.233, 3.55, (1.43875, 94.93)),
        (-104.089, 0.15, None),
        (20.468, 2.93, (1.59282, 68.63)),  # 5
        (194.731, d6, None),
        (40.248, 0.4, (1.883, 40.76)),
        (5.841, 2.63, None),
        (-7.633, 0.45, (1.74156, 49.21)),
        (29.063, 0.45, None),  # 10
        (22.92, 1.46, (1.94595, 17.98)),
        (-30.99, d12, None),
        (INF, 0.66, None),  # 13: stop
        (5.675, 1.99, (1.58313, 59.46)),
        (-366.065, 0.5, None),  # 15
        (14.038, 0.82, (1.91082, 35.25)),
        (4.048, 2.4, (1.48749, 70.23)),
        (-13.571, d18, None),
        (-35.83, 0.43, (1.51633, 64.14)),
        (9.415, d20, None),  # 20
        (25.415, 1.69, (1.4971, 81.56)),
        (-12.042, d22, None),
        (INF, 1.0, (1.51633, 64.14)),
        (INF, 0.4, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9158098B2/example-2")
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

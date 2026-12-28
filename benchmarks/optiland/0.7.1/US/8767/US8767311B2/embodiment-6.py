"""US8767311B2/embodiment-6: zoom lens, 7 elements, 3.54 to 9.71 mm, f/3.07 to 6.22. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d7, d13, d15, d17
    1: (3.54, 3.07, 39.815, 5.56, 1.13, 1.7, 0.05),
    2: (5.57, 4.31, None, 3.59, 2.33, 0.75, 1.76),
    3: (9.71, 6.22, None, 0.45, 3.88, 0.46, 3.65),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, 6.88505e-04, 0.0, 0.0),
    3: (0.0, 2.08932e-04, 7.85502e-05, -1.17154e-06),
    8: (0.0, -1.6783e-03, 3.79238e-04, 0.0),
    9: (0.0, 3.44945e-03, 5.80105e-04, 0.0),
    14: (0.0, -3.89612e-03, -1.332e-03, 0.0),
    15: (0.0, 1e-03, -1.15519e-03, 0.0),
    16: (0.0, -9.62673e-03, -9.50932e-05, 4.952e-05),
    17: (0.0, -1.09946e-04, 0.0, 7.53191e-06),
}  # fmt: skip


def rows(d7, d13, d15, d17):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 0.0, None),  # 1
        (11.672, 0.6, (1.864, 40.58)),
        (4.093, 2.24, None),
        (INF, 5.9, (1.883, 40.76)),
        (INF, 0.05, None),  # 5
        (3.765, 0.8, (2.0027, 19.32)),
        (3.577, d7, None),
        (3.612, 1.18, (1.497, 81.54)),
        (-9.683, 0.15, None),
        (INF, 0.2, None),  # 10: stop
        (9.866, 1.0, (1.72916, 54.68)),
        (-8.746, 1.0, (1.5927, 35.31)),
        (3.204, d13, None),
        (48.597, 1.2, (1.497, 81.54)),
        (-3.485, d15, None),  # 15
        (-3.953, 0.45, (1.864, 40.58)),
        (-25.575, d17, None),
        (INF, 0.5, None),
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.5, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8767311B2/embodiment-6")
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

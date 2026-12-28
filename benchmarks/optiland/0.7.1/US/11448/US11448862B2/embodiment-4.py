"""US11448862B2/embodiment-4: zoom lens, 17 elements, 56.9 to 241.3 mm, f/4.68 to 6.55. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d5, d10, d21, d24, d26, d30
    1: (56.9, 4.68, 13.5, 1.39, 11.64, 8.0, 12.84, 13.5, 13.47),
    2: (130.0, 5.88, 6.0, 39.62, 8.48, 4.17, 17.94, 7.68, 21.19),
    3: (241.3, 6.55, 3.24, 52.46, 1.51, 1.0, 16.63, 1.0, 39.32),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    27: (0.0, 1.35565e-05, 5.97629e-08, -1.22936e-09, 1.834e-11, -8.70844e-14),
}  # fmt: skip


def rows(d5, d10, d21, d24, d26, d30):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (50.864, 4.08, (1.497, 81.5)),  # 1
        (307.519, 0.15, None),
        (53.5, 1.5, (1.883, 40.8)),
        (31.167, 5.25, (1.497, 81.5)),
        (180.861, d5, None),  # 5
        (-246.352, 0.8, (1.76385, 48.5)),
        (12.863, 2.58, (1.85478, 24.8)),
        (53.53, 0.61, None),
        (-132.104, 0.7, (1.76385, 48.5)),
        (44.839, d10, None),  # 10
        (INF, 0.1, None),  # 11: stop
        (61.385, 1.71, (1.7725, 49.6)),
        (-71.862, 0.15, None),
        (28.076, 2.36, (1.497, 81.5)),
        (-42.418, 0.8, (2.0509, 26.9)),  # 15
        (121.058, 7.3, None),
        (240.613, 0.7, (2.0509, 26.9)),
        (21.375, 2.5, (1.51742, 52.4)),
        (-45.645, 0.1, None),
        (25.049, 2.05, (1.834, 37.2)),  # 20
        (-151.724, d21, None),
        (129.389, 1.21, (1.85896, 22.7)),
        (-73.555, 0.7, (1.72916, 54.7)),
        (15.751, d24, None),
        (232.809, 2.91, (1.6968, 55.5)),  # 25
        (-26.286, d26, None),
        (-34.927, 1.29, (1.5311, 55.9)),
        (-34.25, 0.62, None),
        (-23.969, 1.0, (1.61997, 63.9)),
        (90.458, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11448862B2/embodiment-4")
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

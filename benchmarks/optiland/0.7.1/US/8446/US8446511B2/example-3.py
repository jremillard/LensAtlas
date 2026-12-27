"""US8446511B2/example-3: zoom lens, 11 elements, 14.286 to 40.646 mm, f/3.46 to 5.76. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d3, d9, d10, d18, d21
    1: (14.28613, 3.4631, 40.1, 0.68512, 25.8878, 10.85526, 1.77452, 12.92301),
    2: (24.22181, 3.7093, None, 12.40038, 4.96713, 14.37143, 0.88219, 20.0277),
    3: (40.6461, 5.7579, None, 17.47148, 3.51471, 1.41718, 2.12217, 27.66855),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.9265e-05, -6.2937e-09, 4.6374e-10, 0.0),
    11: (0.0, 3.2099e-05, -1.3503e-07, -3.0828e-09, 3.274e-11),
    13: (0.0, -1.4389e-04, -3.7673e-07, -1.0129e-09, 0.0),
    14: (0.0, 1.7473e-04, -1.1789e-06, 1.0866e-08, 0.0),
    21: (0.0, 1.1147e-07, 1.2507e-07, -6.9935e-10, 0.0),
}  # fmt: skip


def rows(d3, d9, d10, d18, d21):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (83.1725, 1.5, (1.94595, 17.98)),  # 1
        (64.2611, 4.5, (1.6968, 55.53)),
        (-35400.0, d3, None),
        (-1705.6554, 1.2, (1.79952, 42.22)),
        (14.8599, 5.3066, None),  # 5
        (46.5893, 1.1, (1.6935, 53.2)),
        (21.5202, 2.217, None),
        (24.747, 3.5, (1.84666, 23.78)),
        (92.1471, d9, None),
        (INF, d10, None),  # 10: stop
        (17.8917, 2.4, (1.76802, 49.24)),
        (29.4476, 4.1144, None),
        (10.4931, 6.0, (1.497, 81.54)),
        (-16.518, 0.0826, None),
        (-52.074, 1.0, (1.8, 29.84)),  # 15
        (13.8317, 3.5271, None),
        (83.9594, 2.2, (1.7725, 49.6)),
        (-45.3905, d18, None),
        (42.5129, 1.0, (1.7725, 49.6)),
        (14.4299, 1.0, (1.63387, 23.38)),  # 20
        (21.7322, d21, None),
        (INF, 4.2, (1.51633, 64.14)),
        (INF, 1.914, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8446511B2/example-3")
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

"""US10656399B2/example-2: zoom lens, 18 elements, 4.85 to 173.47 mm, f/1.67 to 3.99. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d10, d17, d25, d28
    1: (4.85, 1.67, 32.695, 0.61, 47.76, 18.49, 5.96),
    2: (28.43, 2.89, None, 32.21, 16.15, 7.28, 17.17),
    3: (173.47, 3.99, None, 46.16, 2.2, 18.44, 6.01),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 5.52808e-05, -3.98573e-07, 3.41394e-10),
    19: (0.0, -1.92794e-05, 1.64334e-07, 0.0),
    20: (0.0, 5.13923e-05, 2.41278e-07, 0.0),
    26: (0.0, -2.62052e-05, 0.0, 0.0),
    29: (0.0, -1.8081e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d10, d17, d25, d28):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (457.432, 1.46, (1.7725, 49.6)),  # 1
        (72.501, 11.41, (1.43875, 94.93)),
        (-186.335, 1.28, None),
        (104.633, 1.0, (1.741, 52.64)),
        (56.694, 7.97, (1.43875, 94.93)),  # 5
        (2211.34, 0.1, None),
        (54.546, 7.35, (1.43875, 94.93)),
        (533.939, 0.1, None),
        (45.012, 5.99, (1.43875, 94.93)),
        (181.373, d10, None),  # 10
        (83.775, 1.1, (1.75501, 51.16)),
        (7.25, 4.5, None),
        (-11.897, 0.52, (1.7725, 49.6)),
        (-127.637, 0.46, None),
        (27.639, 3.0, (1.84666, 23.78)),  # 15
        (-28.203, 0.5, (1.72916, 54.68)),
        (265.802, d17, None),
        (INF, 1.2, None),  # 18: stop
        (18.408, 5.0, (1.497, 81.54)),
        (-74.837, 0.66, None),  # 20
        (-1482.452, 0.7, (1.90043, 37.37)),
        (144.876, 3.7, (1.497, 81.61)),
        (-22.817, 0.2, None),
        (102.675, 0.6, (1.7725, 49.6)),
        (22.345, d25, None),  # 25
        (19.296, 5.3, (1.43875, 94.93)),
        (-17.975, 0.6, (1.84666, 23.78)),
        (-23.522, d28, None),
        (36.51, 0.7, (1.883, 40.76)),
        (8.416, 3.39, (1.53172, 48.84)),  # 30
        (-26.527, 6.11, None),
        (INF, 2.1, (1.51633, 64.14)),
        (INF, 1.6, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10656399B2/example-2")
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

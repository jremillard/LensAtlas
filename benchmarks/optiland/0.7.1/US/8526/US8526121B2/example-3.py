"""US8526121B2/example-3: zoom lens, 14 elements, 3.47 to 11.96 mm, f/1.85 to 2.49. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d9, d17, d18, d24, d27
    1: (3.47, 1.85, 41.12, 0.5, 33.15, 20.88, 7.65, 9.0),
    2: (25.36, 3.07, 6.81, 23.11, 4.73, 8.3, 18.73, 16.31),
    3: (67.78, 3.5, 2.56, 31.17, 2.48, 2.35, 22.7, 12.48),
    4: (41.98, 3.33, 4.13, 28.02, 2.87, 5.4, 18.42, 16.47),
    5: (11.96, 2.49, 14.22, 12.35, 14.2, 10.92, 23.91, 9.82),
}

ASPHERES = {  # surface: K, A4, A6, A8
    19: (0.609674, -7.30919e-05, -3.9876e-07, -4.94478e-09),
    23: (1.60236, -6.13804e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d9, d17, d18, d24, d27):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (-994.625, 1.35, (1.85997, 32.6)),  # 1
        (33.776, 3.53, None),
        (191.93, 2.56, (1.81382, 45.4)),
        (-361.868, 0.18, None),
        (36.909, 1.35, (1.90824, 26.3)),  # 5
        (30.666, 4.21, (1.55001, 64.1)),
        (-127.659, 0.18, None),
        (42.705, 3.08, (1.74733, 52.2)),
        (-182.732, d9, None),
        (349.261, 0.7, (1.88299, 40.8)),  # 10
        (7.885, 3.23, None),
        (-26.984, 0.6, (1.92286, 18.9)),
        (-110.745, 1.16, None),
        (-16.571, 0.6, (1.88227, 40.8)),
        (-1925.456, 0.23, None),  # 15
        (36.337, 2.04, (1.92286, 18.9)),
        (-22.749, d17, None),
        (INF, d18, None),  # 18: stop
        (12.991, 3.57, (1.58313, 59.4)),
        (-700.184, 5.32, None),  # 20
        (27.478, 0.6, (1.84666, 23.9)),
        (11.227, 0.66, None),
        (17.366, 2.37, (1.58313, 59.4)),
        (-500.0, d24, None),
        (13.925, 3.3, (1.48749, 70.4)),  # 25
        (-22.518, 1.1, (1.84666, 23.9)),
        (-62.367, d27, None),
        (INF, 0.5, (1.51633, 64.1)),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8526121B2/example-3")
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

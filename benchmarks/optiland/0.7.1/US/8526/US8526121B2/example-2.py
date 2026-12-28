"""US8526121B2/example-2: zoom lens, 14 elements, 3.35 to 38.2 mm, f/1.85 to 3.5. Optiland 0.7.1.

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
    1: (3.35, 1.85, 42.11, 0.5, 32.88, 10.19, 5.9, 3.52),
    2: (16.31, 3.07, 10.52, 23.04, 10.34, 2.28, 10.22, 7.1),
    3: (38.2, 3.5, 4.53, 31.08, 2.3, 2.17, 10.5, 6.93),
}

ASPHERES = {  # surface: K, A4, A6, A8
    19: (0.14768, -7.21471e-05, 4.71537e-09, -2.68497e-09),
    20: (0.0, 4.26534e-05, 4.8745e-07, 0.0),
    23: (-0.25524, -5.41365e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d9, d17, d18, d24, d27):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (-99.101, 1.35, (1.90721, 27.9)),  # 1
        (37.844, 1.82, None),
        (42.833, 3.36, (1.48749, 70.4)),
        (530.218, 0.18, None),
        (126.072, 0.55, (1.90942, 25.4)),  # 5
        (63.15, 4.15, (1.883, 40.8)),
        (-62.932, 0.18, None),
        (39.838, 3.57, (1.883, 40.8)),
        (343.83, d9, None),
        (68.427, 0.7, (1.91316, 23.6)),  # 10
        (7.135, 2.5, None),
        (-42.334, 0.6, (1.90253, 31.7)),
        (22.079, 1.77, None),
        (-12.259, 1.44, (1.88294, 40.8)),
        (-30.772, 0.1, None),  # 15
        (53.054, 2.28, (1.92286, 18.9)),
        (-16.86, d17, None),
        (INF, d18, None),  # 18: stop
        (10.555, 3.12, (1.58313, 59.4)),
        (-64.128, 6.34, None),  # 20
        (59.706, 1.0, (1.79088, 23.2)),
        (7.065, 1.1, None),
        (8.61, 4.43, (1.58313, 59.4)),
        (-500.0, d24, None),
        (9.655, 3.31, (1.48749, 70.4)),  # 25
        (-14.871, 1.1, (1.92286, 18.9)),
        (-30.439, d27, None),
        (INF, 0.5, (1.51633, 64.1)),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8526121B2/example-2")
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

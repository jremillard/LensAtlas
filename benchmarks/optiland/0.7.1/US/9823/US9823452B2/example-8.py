"""US9823452B2/example-8: zoom lens, 9 elements, 14.27 to 41.17 mm, f/3.6 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d4, d6, d12, d18
    1: (14.27, 3.6, 40.355, 8.0, 9.03, 5.6, 1.26),
    2: (24.26, 4.5, None, 6.35, 4.1, 2.93, 11.48),
    3: (41.17, 5.8, None, 4.97, 1.0, 1.0, 27.23),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -4.13906e-05, -8.9055e-08, -3.97702e-09, 3.2658e-11, -2.31006e-13),
    7: (0.0, -6.61462e-05, 9.10274e-08, 0.0, 0.0, 0.0),
    8: (0.225, 6.99593e-05, 1.969e-08, 0.0, 0.0, 0.0),
    17: (0.0, 8.84124e-05, 7.38725e-07, 0.0, 0.0, 0.0),
    18: (0.0, 2.08683e-05, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d6, d12, d18):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (69.483, 1.8, (1.76802, 49.24)),  # 1
        (12.316, 4.4, None),
        (17.751, 2.8, (1.84666, 23.78)),
        (33.966, d4, None),
        (-16.5, 1.2, (1.883, 40.76)),  # 5
        (-34.698, d6, None),
        (12.895, 2.8, (1.72903, 54.04)),
        (-32.267, 1.3, None),
        (INF, 3.79, None),  # 9: stop
        (109.18, 1.0, (2.001, 29.13)),  # 10
        (8.803, 3.9, (1.497, 81.54)),
        (-13.725, d12, None),
        (-22.021, 1.5, (1.51742, 52.43)),
        (-119.884, 1.2, None),
        (121.348, 4.0, (1.84666, 23.78)),  # 15
        (-24.716, 3.3, None),
        (-11.793, 1.5, (1.61881, 63.85)),
        (-184.374, d18, None),
        (INF, 2.5, (1.51633, 64.14)),
        (INF, 0.5, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9823452B2/example-8")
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

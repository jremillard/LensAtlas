"""US8810916B2/example-1: zoom lens, 8 elements, 8.29 to 24.45 mm, f/4.38 to 6.96. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d12, d14
    1: (8.29, 4.38, 37.465, 15.33, 1.1, 2.81),
    2: (14.24, 5.59, None, 7.4, 3.43, 8.41),
    3: (24.45, 6.96, None, 1.1, 15.13, 3.01),
}

ASPHERES = {  # surface: K, A4, A6
    11: (0.0, -1.67789e-03, -2.4804e-05),
    12: (0.0, -8.02769e-04, -1.04031e-05),
    13: (0.0, 6.77098e-05, 0.0),
    14: (0.0, 1.64214e-04, 0.0),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (35.436, 0.7, (1.72916, 54.68)),  # 1
        (6.764, 2.29, None),
        (-34.065, 0.7, (1.816, 46.62)),
        (14.728, 0.3, None),
        (12.124, 3.31, (1.78472, 25.68)),  # 5
        (-310.742, d6, None),
        (INF, 1.0, None),  # 7: stop
        (7.831, 3.31, (1.48749, 70.23)),
        (-17.364, 0.7, (1.84666, 23.78)),
        (-222.131, 0.84, None),  # 10
        (-14.635, 1.38, (1.58913, 61.14)),
        (-7.214, d12, None),
        (-910.702, 0.7, (1.51633, 64.14)),
        (20.976, d14, None),
        (-39.765, 0.99, (1.51823, 58.9)),  # 15
        (-23.239, 16.21, None),
        (INF, 1.0, (1.51633, 64.14)),
        (INF, 1.82, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8810916B2/example-1")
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

"""US7006302B2/example-6: zoom lens, 8 elements, 39.3 to 145 mm, f/6 to 13.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d12, d16
    1: (39.3, 6.0, 28.0, 5.0, 12.31, 8.01),
    2: (75.5, 9.62, 15.54, 12.36, 6.7, 24.82),
    3: (145.0, 13.46, 8.34, 22.27, 1.2, 49.06),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 2.29392e-04, 5.36754e-06, 4.12089e-07, -7.80776e-09),
    12: (0.0, 4.39654e-04, 5.73833e-06, 4.82773e-07, -2.32232e-09),
    13: (0.0, -4.89087e-05, -3.99395e-06, 7.75429e-08, -3.04718e-10),
    14: (0.0, -1.67127e-04, -3.42909e-06, 3.93583e-08, -8.84275e-11),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (-19.527, 1.2, (1.84666, 23.78)),  # 1
        (-25.488, 0.2, None),
        (25.352, 3.07, (1.497, 81.54)),
        (-53.72, d4, None),
        (INF, 1.2, None),  # 5: stop
        (-18.8, 1.0, (1.8061, 40.92)),
        (8.751, 1.99, (1.62004, 36.26)),
        (89.311, 0.5, None),
        (10.487, 2.8, (1.54814, 45.79)),
        (-38.503, 0.76, None),  # 10
        (-136.104, 2.07, (1.58313, 59.38)),
        (-21.007, d12, None),
        (-44.573, 2.5, (1.52542, 55.78)),
        (-57.663, 2.68, None),
        (-11.167, 1.5, (1.7725, 49.6)),  # 15
        (-190.231, d16, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7006302B2/example-6")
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

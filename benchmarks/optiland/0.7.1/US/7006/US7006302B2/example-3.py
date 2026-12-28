"""US7006302B2/example-3: zoom lens, 8 elements, 38.818 to 144.801 mm, f/6 to 13.2. Optiland 0.7.1.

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
    1: (38.818, 6.0, 28.3, 5.23, 10.24, 8.12),
    2: (75.5, 9.0, 15.49, 12.7, 5.28, 24.51),
    3: (144.801, 13.2, 8.37, 19.45, 1.5, 51.53),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -3.55187e-05, 1.71517e-06, -3.69501e-08, 4.85472e-09),
    12: (0.0, 6.82308e-05, 2.47951e-06, -1.46156e-07, 6.0216e-09),
    13: (0.0, -3.09657e-05, -1.40319e-06, -9.80829e-09, 1.77581e-10),
    14: (0.0, -1.66743e-04, -1.34209e-06, -5.80797e-09, -1.58937e-12),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (-23.27, 1.2, (1.84666, 23.78)),  # 1
        (-30.392, 0.2, None),
        (22.651, 3.32, (1.497, 81.54)),
        (-111.105, d4, None),
        (INF, 1.61, None),  # 5: stop
        (-28.916, 1.1, (1.84666, 23.78)),
        (-1917.404, 0.54, None),
        (27.241, 3.34, (1.62588, 35.7)),
        (-6.497, 1.1, (1.788, 47.37)),
        (41.867, 0.4, None),  # 10
        (28.0, 3.47, (1.58313, 59.38)),
        (-10.397, d12, None),
        (-62.176, 3.1, (1.52542, 55.78)),
        (-104.442, 2.54, None),
        (-11.0, 1.5, (1.7725, 49.6)),  # 15
        (-644.993, d16, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7006302B2/example-3")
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

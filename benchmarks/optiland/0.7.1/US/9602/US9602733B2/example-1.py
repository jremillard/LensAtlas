"""US9602733B2/example-1: zoom lens, 8 elements, 14.54 to 41.84 mm, f/3.96 to 6.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d12, d14
    1: (14.54, 3.96, 41.365, 22.78, 4.82, 7.18),
    2: (30.53, 5.59, None, 5.17, 11.03, 12.44),
    3: (41.84, 6.84, None, 1.3, 14.0, 18.25),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 1.04519e-04, 9.46949e-07, 0.0, 0.0),
    8: (0.0, 2.70732e-04, 2.19929e-06, 0.0, 0.0),
    14: (0.0, -1.22363e-05, 4.07279e-06, -2.39287e-07, 4.55669e-09),
    16: (0.0, 8.2566e-06, -1.07341e-07, 3.37348e-10, 0.0),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (42.568, 1.0, (1.883, 40.76)),  # 1
        (13.0, 4.7, None),
        (-43.642, 1.0, (1.58313, 59.38)),
        (39.571, 0.3, None),
        (22.024, 2.74, (1.84666, 23.78)),  # 5
        (70.155, d6, None),
        (11.48, 2.62, (1.8061, 40.92)),
        (17.915, 1.5, None),
        (INF, 1.2, None),  # 9: stop
        (35.545, 1.0, (1.80518, 25.42)),  # 10
        (11.913, 2.88, (1.59201, 67.02)),
        (-16.863, d12, None),
        (-754.403, 1.0, (1.52542, 55.78)),
        (13.413, d14, None),
        (169.036, 3.98, (1.52542, 55.78)),  # 15
        (-27.44, 12.64, None),
        (INF, 2.5, (1.51633, 64.14)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9602733B2/example-1")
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

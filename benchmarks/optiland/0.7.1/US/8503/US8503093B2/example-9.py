"""US8503093B2/example-9: zoom lens, 6 elements, 3.63 to 16.35 mm, f/2.72 to 6.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12, d14
    1: (3.63, 2.72, 43.33, 10.422, 2.948, 1.519, 0.400847),
    2: (7.7, 4.07, None, 3.57, 6.712, 1.635, 0.405221),
    3: (16.35, 6.95, None, 0.334, 14.999, 1.892, 0.422433),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (5.352, -7.9897e-04, -6.0381e-05, 3.8609e-06, 1.2414e-07),
    4: (0.0, -1.1791e-03, -2.3964e-05, 2.9507e-06, 6.63e-08),
    5: (-0.165, -1.178e-03, 0.0, 0.0, 0.0),
    6: (0.0, 6.4163e-04, 0.0, 0.0, 0.0),
    12: (0.0, 1.3503e-03, -7.8321e-05, 2.4062e-06, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius, thickness, (index, Abbe number)."""
    return [
        (-102.4852, 0.7, (1.755, 52.3)),  # 1
        (4.4036, 1.25, None),
        (10.3541, 1.65, (1.632, 23.4)),
        (75.6572, d4, None),
        (4.5335, 1.4, (1.59201, 67.1)),  # 5
        (-11.0929, 0.0, None),
        (INF, 0.1, None),  # 7: stop
        (3.8877, 1.25, (1.7725, 49.6)),
        (-23.255, 0.4, (1.85026, 32.4)),
        (2.3444, d10, None),  # 10
        (83.7966, 1.75, (1.5311, 56)),
        (-7.4763, d12, None),
        (INF, 0.71, (1.5168, 64.1)),
        (INF, d14, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8503093B2/example-9")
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

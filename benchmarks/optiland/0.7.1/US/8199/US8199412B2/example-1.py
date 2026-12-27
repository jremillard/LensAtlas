"""US8199412B2/example-1: zoom lens, 11 elements, 5.13 to 24.42 mm, f/4 to 5.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d7, d12, d13, d21, d23
    1: (5.13, 4.0, 37.65, 1.05, 7.5, 9.01, 2.4, 3.05),
    2: (6.98, 4.57, None, 2.64, 5.91, 7.63, 3.87, 2.96),
    3: (10.7, 5.35, None, 4.94, 3.62, 5.96, 5.29, 3.22),
    4: (16.98, 4.72, None, 6.79, 1.74, 3.58, 7.83, 3.05),
    5: (24.42, 5.98, None, 7.78, 0.79, 0.79, 10.04, 3.63),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -1.30296e-05, -1.72516e-07, -4.57973e-08, -3.65013e-11),
    6: (0.086, 1.58156e-04, -6.04002e-07, -2.35725e-08, -1.70443e-10),
    8: (0.0, -8.39738e-05, -8.3907e-06, 1.61015e-06, -7.56838e-08),
    9: (0.0, -3.54978e-04, 4.67756e-06, 7.65112e-07, -8.00342e-08),
    14: (0.0, -4.36499e-04, 5.54224e-06, -1.82664e-07, 2.19117e-09),
    15: (0.0, 9.50329e-05, 6.87659e-06, -7.97347e-08, 0.0),
    22: (0.0, -5.9864e-05, 1.80063e-05, -4.7854e-06, 1.9782e-07),
    23: (0.0, 1.21699e-05, -4.87808e-06, -3.87705e-06, 1.8399e-07),
}  # fmt: skip


def rows(d7, d12, d13, d21, d23):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (44.268, 0.68, (2.00069, 25.46)),  # 1
        (10.041, 2.56, None),
        (INF, 8.05, (1.84666, 23.78)),
        (INF, 0.2, None),
        (17.697, 2.69, (1.6935, 53.21)),  # 5
        (-11.939, -0.49, None),
        (INF, d7, None),
        (-12.054, 0.68, (1.8061, 40.92)),
        (33.144, 0.6, None),
        (-23.549, 1.68, (1.92286, 20.88)),  # 10
        (-8.026, 0.47, (1.816, 46.62)),
        (292.962, d12, None),
        (INF, d13, None),  # 13: stop
        (6.573, 2.75, (1.497, 81.54)),
        (-15.251, 0.2, None),  # 15
        (16.049, 3.86, (1.497, 81.54)),
        (-5.608, 0.49, (1.72916, 54.68)),
        (-91.909, 0.58, None),
        (8.366, 0.49, (2.00069, 25.46)),
        (4.072, 1.92, (1.58913, 61.14)),  # 20
        (4.667, d21, None),
        (14.08, 1.79, (1.53071, 55.6)),
        (-87.113, d23, None),
        (INF, 0.49, (1.51633, 64.14)),
        (INF, 0.49, None),  # 25
        (INF, 0.49, (1.51633, 64.14)),
        (INF, 0.36, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8199412B2/example-1")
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

"""US10502937B2/example-18: zoom lens, 13 elements, 3.9 to 57.28 mm, f/1.62 to 3.53. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d17, d19
    1: (3.9, 1.62, 44.49, 0.6, 42.39, 10.56, 3.06, 8.51),
    2: (14.94, 2.65, None, 24.79, 18.2, 2.42, 7.46, 12.25),
    3: (57.28, 3.53, None, 41.72, 1.27, 1.2, 14.26, 6.68),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 7.05088e-05, -9.89939e-07, 5.39911e-09, -2.86165e-11),
    9: (0.0, -1.55537e-05, -9.45234e-07, 5.80775e-09, -1.24163e-11),
    13: (0.0, 1.08488e-05, 7.95359e-08, 0.0, 0.0),
    14: (0.0, 4.20909e-05, 3.88176e-08, 0.0, 0.0),
    18: (0.0, -1.55872e-04, 7.168e-07, 0.0, 0.0),
    19: (0.0, -2.22811e-04, -4.00081e-07, 0.0, 0.0),
    20: (0.0, 4.41342e-05, 5.95755e-07, 0.0, 0.0),
    21: (0.0, 1.82459e-04, 6.24812e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d17, d19):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (85.19, 1.6, (2.001, 29.13)),  # 1
        (39.861, 9.65, (1.6516, 58.55)),
        (455.716, 0.25, None),
        (38.804, 5.65, (1.72916, 54.68)),
        (117.303, d5, None),  # 5
        (104.067, 1.0, (1.7725, 49.6)),
        (9.697, 6.5, None),
        (-20.736, 0.8, (1.8208, 42.71)),
        (22.32, 3.2, None),
        (60.66, 4.48, (1.85478, 24.8)),  # 10
        (-40.377, d11, None),
        (INF, d12, None),  # 12: stop
        (20.221, 5.15, (1.80625, 40.91)),
        (-515.025, 2.29, None),
        (17.033, 1.08, (1.92119, 23.96)),  # 15
        (9.676, 4.3, (1.43875, 94.66)),
        (-28.538, d17, None),
        (-24.441, 1.0, (1.53071, 55.69)),
        (14.433, d19, None),
        (20.095, 5.0, (1.53071, 55.69)),  # 20
        (-20.556, 1.18, None),
        (22.434, 0.96, (1.85478, 24.8)),
        (7.755, 4.2, (1.6779, 55.34)),
        (-47.865, 1.9, None),
        (INF, 1.66, (1.51633, 64.14)),  # 25
        (INF, 1.1, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.4, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10502937B2/example-18")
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

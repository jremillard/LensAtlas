"""US8526121B2/example-4: zoom lens, 14 elements, 4.22 to 41.24 mm, f/1.85 to 3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d9, d17, d24, d27
    1: (4.22, 1.85, 35.66, 0.5, 29.36, 9.13, 9.64),
    2: (17.48, 3.07, 9.83, 20.07, 9.79, 3.68, 15.08),
    3: (41.24, 3.5, 4.2, 27.04, 2.82, 4.08, 14.69),
}

ASPHERES = {  # surface: K, A4, A6, A8
    19: (-0.114265, -4.17527e-05, -1.37092e-07, -4.85474e-09),
    23: (-0.976842, -6.57267e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d9, d17, d24, d27):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (-72.176, 1.35, (1.767, 30.6)),  # 1
        (49.925, 3.17, None),
        (533.858, 3.27, (1.71756, 55.1)),
        (-74.913, 0.18, None),
        (49.996, 1.35, (1.54745, 43.1)),  # 5
        (29.995, 5.94, (1.48749, 70.4)),
        (-112.011, 0.18, None),
        (32.296, 4.02, (1.72916, 54.7)),
        (714.717, d9, None),
        (41.271, 0.7, (1.71142, 55.3)),  # 10
        (6.512, 3.07, None),
        (-122.871, 0.6, (1.92286, 18.9)),
        (-55.4, 0.6, None),
        (-23.643, 0.6, (1.72916, 54.7)),
        (17.051, 0.54, None),  # 15
        (11.776, 1.69, (1.92286, 18.9)),
        (23.221, d17, None),
        (INF, 2.15, None),  # 18: stop
        (11.229, 2.8, (1.58313, 59.4)),
        (-1000.0, 2.62, None),  # 20
        (24.582, 0.6, (1.84666, 23.9)),
        (12.0, 0.6, None),
        (22.519, 2.01, (1.58313, 59.4)),
        (-500.0, d24, None),
        (14.491, 3.23, (1.51633, 64.1)),  # 25
        (-10.716, 0.6, (1.84666, 23.9)),
        (-20.786, d27, None),
        (INF, 0.5, (1.51633, 64.1)),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8526121B2/example-4")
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

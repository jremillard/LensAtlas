"""US9158098B2/example-6: zoom lens, 12 elements, 4.55 to 174.87 mm, f/3.88 to 6.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d8, d14, d20, d22, d24
    1: (4.55, 3.88, 42.4, 0.44, 17.47, 0.8, 3.17, 8.57),
    2: (28.21, 5.0, None, 19.92, 6.7, 14.91, 4.08, 4.33),
    3: (174.87, 6.4, None, 29.43, 0.5, 8.99, 26.23, 1.4),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 5.33768e-04, -4.52696e-06, -7.0637e-08, 2.17837e-09),
    10: (0.0, 3.65845e-04, 9.26416e-06, -4.97531e-07, 3.59183e-08),
    16: (0.0, -3.15331e-04, -2.12781e-06, -2.36001e-07, 1.25714e-08),
    17: (0.0, 2.81533e-04, -8.19928e-06, 2.16359e-07, 7.26872e-09),
    20: (0.0, -1.88851e-04, 4.57536e-06, -7.26281e-07, -4.6229e-09),
    22: (0.0, -1.22024e-05, 2.537e-06, 1.88302e-07, -1.39628e-08),
    23: (0.0, -2.90471e-04, 1.30652e-05, -1.37328e-07, 1.30885e-09),
    24: (0.0, -9.84317e-05, 8.99929e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d14, d20, d22, d24):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (76.944, 1.0, (1.91082, 35.25)),  # 1
        (36.94, 0.1, None),
        (38.129, 3.37, (1.497, 81.54)),
        (-2000.0, 0.1, None),
        (36.915, 3.38, (1.43875, 94.93)),  # 5
        (525.263, 0.1, None),
        (29.122, 3.3, (1.43875, 94.93)),
        (139.806, d8, None),
        (-28.378, 0.43, (1.864, 40.58)),
        (8.375, 2.11, None),  # 10
        (-9.529, 0.45, (1.72916, 54.68)),
        (17.272, 0.57, None),
        (21.139, 1.45, (1.94595, 17.98)),
        (-37.154, d14, None),
        (INF, 0.66, None),  # 15: stop
        (7.26, 2.85, (1.58313, 59.46)),
        (-20.028, 1.05, None),
        (59.13, 1.0, (1.91082, 35.25)),
        (5.387, 3.1, (1.48749, 70.23)),
        (-12.788, d20, None),  # 20
        (66.179, 0.76, (1.497, 81.54)),
        (11.681, d22, None),
        (25.83, 1.94, (1.4971, 81.56)),
        (-14.918, d24, None),
        (INF, 1.0, (1.51633, 64.14)),  # 25
        (INF, 0.4, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9158098B2/example-6")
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

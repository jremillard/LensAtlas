"""US8238035B2/example-2: zoom lens, 15 elements, 14.28 to 147.01 mm, f/4.08 to 5.77. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d6, d13, d15, d16, d21, d27
    1: (14.28, 4.08, 40.2, 0.5, 2.143, 14.915, 3.121, 7.972, 13.311),
    2: (45.73, 5.01, None, 23.464, 2.672, 6.807, 1.808, 3.145, 31.519),
    3: (147.01, 5.77, None, 42.341, 4.96, 1.588, 1.2, 0.81, 50.022),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 2.6448e-05, -4.4129e-07, 4.8858e-09, -1.8849e-11),
    17: (-0.6889, -2.1087e-05, 1.2141e-07, 9.1046e-12, -4.2408e-14),
    18: (-12.3523, -6.3481e-06, 1.7798e-07, 1.1496e-11, 1.1345e-13),
    22: (0.0, -2.1321e-05, 7.3064e-08, 1.036e-11, 1.0706e-13),
    23: (0.0, 4.1435e-05, -4.2885e-08, -1.1561e-11, -1.068e-13),
}  # fmt: skip


def rows(d6, d13, d15, d16, d21, d27):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (75.164, 2.1, (1.8, 29.84)),  # 1
        (42.751, 0.2, None),
        (41.65, 7.1, (1.497, 81.54)),
        (-243.697, 0.15, None),
        (40.836, 3.7, (1.618, 63.33)),  # 5
        (73.404, d6, None),
        (150.882, 0.1, (1.5218, 51.16)),
        (124.799, 1.2, (1.883, 40.8)),
        (12.08, 4.009, None),
        (-23.277, 0.9, (1.7725, 49.6)),  # 10
        (33.739, 0.2, None),
        (24.195, 3.7, (1.84666, 23.78)),
        (-24.762, d13, None),
        (-15.321, 0.9, (1.72916, 54.68)),
        (-70.585, d15, None),  # 15
        (INF, d16, None),  # 16: stop
        (15.867, 5.0, (1.59201, 67.02)),
        (-46.84, 0.15, None),
        (22.584, 3.7, (1.618, 63.33)),
        (-132.885, 0.9, (1.85026, 32.27)),  # 20
        (15.736, d21, None),
        (15.981, 5.5, (1.497, 81.54)),
        (-18.389, 0.2, None),
        (-93.625, 7.121, (1.53172, 48.84)),
        (-10.087, 1.2, (1.83481, 42.71)),  # 25
        (14.591, 4.0, (1.71736, 29.52)),
        (-180.484, d27, None),
        (INF, 4.082, (1.51633, 64.14)),
        (INF, 0.745, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8238035B2/example-2")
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

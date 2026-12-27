"""US9557542B2/example-7: zoom lens, 13 elements, 14.61 to 145.8 mm, f/4.56 to 6.42. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d21, d25
    1: (14.61, 4.56, 41.7875, 0.5, 32.84, 2.0, 27.75),
    2: (26.12, 5.14, None, 0.51, 14.42, 14.36, 23.25),
    3: (46.19, 6.29, None, 8.19, 6.73, 26.28, 21.89),
    4: (82.45, 6.42, None, 18.21, 2.13, 35.59, 23.99),
    5: (145.8, 6.42, None, 33.87, 1.5, 13.06, 46.72),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -2.74204e-04, 1.01592e-06, -4.56439e-09),
    9: (0.0, -2.11236e-04, 7.19955e-07, -2.98226e-09),
    13: (0.0, -8.01945e-05, 4.90205e-07, 0.0),
    15: (-0.897, 2.86935e-05, 4.98253e-08, -1.30933e-10),
    16: (0.0, 3.08701e-05, -1.44923e-07, 0.0),
    20: (0.0, -4.33016e-05, -1.4128e-07, 0.0),
    21: (0.0, 1.98329e-05, 5.9087e-08, 0.0),
    24: (0.0, 3.43015e-05, 1.85565e-07, 0.0),
    25: (0.0, 2.5686e-05, 1.74457e-07, 0.0),
}  # fmt: skip


def rows(d5, d13, d21, d25):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (106.124, 0.8, (2.00069, 25.46)),  # 1
        (58.513, 3.9, (1.497, 81.61)),
        (-163.59, 0.1, None),
        (46.549, 2.53, (1.72916, 54.68)),
        (183.798, d5, None),  # 5
        (206.499, 0.9, (1.91082, 35.25)),
        (13.421, 7.11, None),
        (370.353, 0.8, (1.85135, 40.1)),
        (22.642, 0.84, None),
        (54.879, 2.45, (1.95906, 17.47)),  # 10
        (-42.769, 0.55, None),
        (-43.169, 0.8, (1.8061, 40.92)),
        (-593.147, d13, None),
        (INF, 1.0, None),  # 14: stop
        (13.46, 3.61, (1.58313, 59.38)),  # 15
        (-84.873, 3.93, None),
        (59.664, 1.83, (1.497, 81.61)),
        (-28.421, 0.8, (1.91082, 35.25)),
        (14.228, 0.42, None),
        (14.981, 3.3, (1.58313, 59.38)),  # 20
        (-20.665, d21, None),
        (112.0, 0.8, (1.6516, 58.55)),
        (15.437, 1.46, None),
        (19.773, 3.14, (1.52542, 55.78)),
        (70.0, d25, None),  # 25
        (INF, 2.66, (1.51633, 64.14)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9557542B2/example-7")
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

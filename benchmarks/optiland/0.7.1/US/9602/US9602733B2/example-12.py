"""US9602733B2/example-12: zoom lens, 9 elements, 14.35 to 40.95 mm, f/3.64 to 5.83. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d6, d13, d15
    1: (14.35, 3.64, 41.64, 16.82, 4.25, 4.0),
    2: (24.24, 4.45, None, 5.97, 8.81, 5.5),
    3: (40.95, 5.83, None, 0.6, 12.63, 13.84),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 6.18405e-05, 2.82992e-07, -1.72231e-09),
    4: (0.0, 8.80144e-05, 4.63885e-07, -7.09644e-10),
    7: (0.0, -6.32074e-05, -5.95081e-07, -6.00273e-09),
    11: (0.0, -1.30179e-04, -7.86812e-07, -2.63639e-08),
    15: (0.0, 6.45661e-05, -1.91054e-06, 0.0),
    17: (0.0, -3.96751e-06, 1.65529e-08, -4.60492e-11),
}  # fmt: skip


def rows(d6, d13, d15):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (26.253, 0.8, (1.883, 40.76)),  # 1
        (13.01, 3.5, None),
        (-39.585, 0.5, (1.854, 40.39)),
        (38.478, 0.2, None),
        (15.857, 1.5, (1.94595, 17.98)),  # 5
        (29.708, d6, None),
        (8.477, 3.0, (1.76802, 49.24)),
        (15.849, 0.6, (1.8081, 22.76)),
        (9.273, 2.0, None),
        (INF, 1.0, None),  # 10: stop
        (17.709, 2.0, (1.76802, 49.24)),
        (-15.221, 0.4, (1.8081, 22.76)),
        (-35.312, d13, None),
        (28.845, 0.4, (1.58313, 59.38)),
        (10.847, d15, None),  # 15
        (-23.194, 2.8, (1.76802, 49.24)),
        (-15.427, 12.0, None),
        (INF, 3.0, (1.51633, 64.14)),
        (INF, 0.65, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9602733B2/example-12")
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

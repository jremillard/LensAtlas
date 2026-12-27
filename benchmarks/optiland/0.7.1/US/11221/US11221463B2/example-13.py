"""US11221463B2/example-13: zoom lens, 14 elements, 8.14 to 24.79 mm, f/4.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d7, d9, d19
    1: (8.14, 4.08, 55.77, 25.37, 25.81, 1.0),
    2: (14.21, 4.08, None, 7.91, 14.08, 14.95),
    3: (24.79, 4.08, None, 0.3, 5.6, 37.3),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 4.16407e-05, -1.33564e-07, -1.67225e-10, 3.17284e-13),
    4: (-0.788, 7.15666e-05, 5.64282e-08, -3.46771e-09, 8.19242e-12),
    8: (0.0, -5.61126e-06, -2.72213e-07, 6.46605e-10, 0.0),
    9: (0.0, -4.01083e-06, -2.79305e-07, 8.0785e-10, 0.0),
    11: (0.0, -1.14534e-05, -2.35138e-08, -1.98849e-11, 0.0),
    12: (0.0, 1.91802e-05, -5.17539e-08, -6.42213e-10, 0.0),
}  # fmt: skip


def rows(d7, d9, d19):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (47.989, 2.4, (1.7725, 49.6)),  # 1
        (18.795, 2.2, None),
        (19.677, 2.5, (1.7432, 49.34)),
        (10.381, 16.2, None),
        (-30.883, 1.8, (1.437, 95.1)),  # 5
        (40.724, 5.33, (1.90043, 37.37)),
        (13917.619, d7, None),
        (48.676, 3.68, (1.55332, 71.68)),
        (4059.22, d9, None),
        (INF, 0.5, None),  # 10: stop
        (15.485, 6.28, (1.55332, 71.68)),
        (-85.231, 1.73, None),
        (22.227, 1.73, (1.437, 95.1)),
        (81.222, 1.0, (1.816, 46.62)),
        (14.604, 1.0, None),  # 15
        (44.621, 4.34, (1.497, 81.61)),
        (-9.129, 0.9, (1.816, 46.62)),
        (25.766, 3.95, (1.54072, 47.23)),
        (-12.983, d19, None),
        (-321.762, 0.8, (1.74339, 40.17)),  # 20
        (94.155, 0.3, None),
        (24.287, 5.0, (1.53775, 74.7)),
        (-60.967, 1.0, None),
        (-78.174, 1.0, (2.00357, 29.02)),
        (-684.923, 16.21, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11221463B2/example-13")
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

"""US9588324B2/example-6: zoom lens, 12 elements, 12.4 to 35.71 mm, f/1.8 to 2.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d3, d8, d10, d18, d22
    1: (12.4, 1.8, 45.89, 0.5, 3.5, 9.31, 5.76, 0.77),
    2: (21.04, 2.2, None, 7.39, 4.26, 4.41, 3.96, 8.1),
    3: (35.71, 2.42, None, 12.17, 3.5, 1.35, 1.83, 19.88),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 1.55519e-05, -2.0124e-08, -1.9059e-11),
    5: (0.0, -9.23342e-06, 4.57495e-08, 0.0),
    9: (0.0, 1.42525e-05, 8.2723e-08, 0.0),
    11: (0.0, -3.61365e-05, 7.84645e-08, -2.68654e-10),
    12: (0.0, 4.68876e-05, -3.50232e-08, 0.0),
    18: (0.0, 9.79441e-05, -8.38976e-08, 1.3482e-09),
    22: (0.0, -3.65371e-05, 1.20843e-07, 0.0),
}  # fmt: skip


def rows(d3, d8, d10, d18, d22):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (37.936, 1.2, (1.92286, 20.88)),  # 1
        (26.744, 6.97, (1.72916, 54.68)),
        (246.381, d3, None),
        (2438.306, 0.7, (1.85135, 40.1)),
        (12.762, 5.83, None),  # 5
        (-75.676, 0.7, (1.85135, 40.1)),
        (25.739, 3.27, (1.94595, 17.98)),
        (-51.365, d8, None),
        (-16.0, 0.7, (1.85135, 40.1)),
        (-32.294, d10, None),  # 10
        (18.489, 6.35, (1.7432, 49.34)),
        (-27.46, 1.31, None),
        (INF, 1.5, None),  # 13: stop
        (248.146, 0.7, (1.92286, 20.88)),
        (15.0, 3.75, (1.58313, 59.38)),  # 15
        (-264.844, 6.57, None),
        (74.11, 3.99, (1.53071, 55.69)),
        (-16.014, d18, None),
        (-29.733, 1.94, (1.92286, 20.88)),
        (-21.084, 2.98, None),  # 20
        (-21.736, 0.8, (1.85135, 40.1)),
        (88.298, d22, None),
        (INF, 4.0, (1.51633, 64.14)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9588324B2/example-6")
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

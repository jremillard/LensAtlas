"""US9500841B2/example-3: zoom lens, 8 elements, 4.75 to 22.85 mm, f/3.4 to 6.59. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d18
    1: (4.75, 3.4, 43.66, 19.28, 3.16, 3.63, 1.5),
    2: (10.43, 5.77, 19.56, 10.21, 1.51, 15.1, 0.74),
    3: (22.85, 6.59, 9.145, 1.0, 4.81, 21.45, 0.3),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -1.45485e-04, 2.2195e-06, 0.0),
    2: (0.0, -5.53232e-04, -2.78863e-06, 0.0),
    8: (0.0, -2.34578e-04, -1.46857e-06, 0.0),
    9: (0.0, 2.72565e-04, -1.13653e-06, 3.48499e-08),
    18: (-4.76, 6.2853e-04, -2.04495e-05, 0.0),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (-45.306, 0.73, (1.7432, 49.34)),  # 1
        (6.787, 2.14, None),
        (INF, 7.5, (1.83481, 42.71)),
        (INF, 0.2, None),
        (18.439, 1.05, (1.92286, 18.9)),  # 5
        (31.388, d6, None),
        (INF, 0.3, None),  # 7: stop
        (7.369, 2.31, (1.497, 81.61)),
        (-16.14, 0.2, None),
        (7.301, 2.12, (1.51633, 64.14)),  # 10
        (-29.616, 0.65, (1.883, 40.76)),
        (5.949, 0.76, None),
        (18.829, 1.44, (1.497, 81.61)),
        (-11.625, d14, None),
        (49.027, 0.5, (1.51633, 64.14)),  # 15
        (7.28, d16, None),
        (-30.321, 1.37, (1.58313, 59.38)),
        (-6.5, d18, None),
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.5, None),  # 20
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9500841B2/example-3")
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

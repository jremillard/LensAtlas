"""US7006302B2/example-4: zoom lens, 8 elements, 39.3 to 144.897 mm, f/6.21 to 13.22. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d12, d16
    1: (39.3, 6.21, 28.01, 3.97, 10.29, 8.0),
    2: (75.499, 9.14, 15.594, 10.46, 5.26, 24.74),
    3: (144.897, 13.22, 8.4, 17.45, 1.2, 52.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 9.61776e-05, 1.23651e-06, 2.19185e-07, -2.80117e-09),
    12: (0.0, 1.33994e-04, 2.56838e-06, 3.23412e-08, 2.45567e-09),
    13: (0.0, -1.39757e-04, -9.84806e-07, 2.88374e-08, -1.20626e-10),
    14: (0.0, -2.86007e-04, -6.72151e-07, 7.73451e-09, -6.20535e-11),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (-22.735, 1.2, (1.84666, 23.78)),  # 1
        (-29.696, 0.2, None),
        (20.526, 2.86, (1.497, 81.54)),
        (-160.87, d4, None),
        (INF, 1.2, None),  # 5: stop
        (-39.947, 1.5, (1.847, 24)),
        (90.66, 0.85, None),
        (21.49, 3.21, (1.62465, 35.27)),
        (-7.035, 1.3, (1.788, 47.4)),
        (58.357, 0.3, None),  # 10
        (31.58, 4.09, (1.58313, 59.38)),
        (-12.658, d12, None),
        (-73.554, 3.3, (1.52542, 55.78)),
        (-140.034, 2.65, None),
        (-11.0, 1.5, (1.7725, 49.6)),  # 15
        (-376.267, d16, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7006302B2/example-4")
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

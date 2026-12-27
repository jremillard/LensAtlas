"""US8081253B2/example-7: zoom lens, 7 elements, 5.08 to 19.71 mm, f/2.71 to 6.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10, d14
    1: (5.08, 2.71, 39.18, 13.0, 2.6, 3.47),
    2: (8.03, 3.46, None, 7.46, 6.23, 2.94),
    3: (19.71, 6.23, None, 1.3, 18.07, 2.5),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 4.44012e-04, -6.81498e-06, 5.22166e-08),
    2: (-1.079, 7.59676e-04, 3.19513e-06, 0.0),
    6: (-1.617, 1.55861e-03, -3.5353e-06, 0.0),
    7: (0.0, -8.59697e-05, 3.53598e-05, -1.81923e-06),
    10: (0.0, 2.43339e-03, 9.59757e-05, 3.89963e-05),
    11: (0.0, -4.22139e-04, 1.92221e-05, 0.0),
    14: (-1.578, -1.73317e-04, 8.80572e-06, 7.7493e-08),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (-58.855, 0.8, (1.8061, 40.92)),  # 1
        (6.277, 2.16, None),
        (9.471, 1.17, (1.92286, 18.9)),
        (17.0, d4, None),
        (INF, 0.6, None),  # 5: stop
        (4.351, 1.82, (1.58313, 59.38)),
        (-20.893, 0.1, None),
        (7.239, 1.49, (1.816, 46.62)),
        (-9.912, 0.51, (1.90366, 31.31)),
        (3.664, d10, None),  # 10
        (-13.918, 0.8, (1.52542, 55.78)),
        (-14.157, 0.1, None),
        (-28.285, 1.75, (1.52542, 55.78)),
        (-7.381, d14, None),
        (INF, 0.5, (1.54771, 62.84)),  # 15
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8081253B2/example-7")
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

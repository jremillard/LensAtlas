"""US7085071B2/data-3: zoom lens, 8 elements, 5.001 to 14.6 mm, f/2.82 to 4.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d4, d8, d9, d14, d16
    1: (5.00129, 2.8183, 32.6, 1.1003, 9.19626, 6.36534, 3.52296, 1.30081),
    2: (8.6997, 3.491, 18.8, 5.56209, 4.72989, 3.83244, 6.08876, 1.26767),
    3: (14.5996, 4.4109, 11.6, 8.99644, 1.30016, 1.00059, 8.82056, 1.368),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 4.548e-04, -2.7092e-06, 1.5948e-08),
    3: (0.0, -2.9898e-04, -9.7346e-07, -1.6495e-09),
    5: (0.0, 3.7614e-06, 6.5555e-06, -1.9164e-07),
    6: (0.0, -5.1829e-04, 1.0921e-05, -1.6448e-06),
    10: (0.0, -1.4632e-04, -7.8272e-06, -4.4522e-07),
    11: (0.0, 3.0501e-04, -5.0277e-06, -7.2756e-07),
}  # fmt: skip


def rows(d4, d8, d9, d14, d16):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (-11.3542, 12.5, (1.58423, 30.49)),  # 1
        (INF, 0.15, None),
        (9.0445, 2.8, (1.58313, 59.38)),
        (-382.1602, d4, None),
        (-27.3827, 0.9, (1.8061, 40.92)),  # 5
        (5.1693, 0.7, None),
        (7.1225, 1.8, (1.84666, 23.78)),
        (30.6902, d8, None),
        (INF, d9, None),  # 9: stop
        (7.138, 2.5, (1.7432, 49.34)),  # 10
        (-27.5424, 0.15, None),
        (7.2126, 1.9993, (1.58913, 61.14)),
        (-100.0, 0.7, (1.84666, 23.78)),
        (3.9513, d14, None),
        (7.7782, 2.0, (1.618, 63.33)),  # 15
        (-381.4171, d16, None),
        (INF, 1.05, (1.54771, 62.84)),
        (INF, 0.8, None),
        (INF, 0.8, (1.51633, 64.14)),
        (INF, 1.0, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7085071B2/data-3")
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

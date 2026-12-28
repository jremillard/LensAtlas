"""US10156707B2/example-5: zoom lens, 8 elements, 4.63 to 34.92 mm, f/3.78 to 6.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d14, d16
    1: (4.63, 3.78, 42.0, 0.322, 10.249, 5.115, 2.914),
    2: (12.5, 5.51, 18.29, 4.693, 4.071, 9.478, 4.639),
    3: (34.92, 6.79, 6.625, 11.924, 0.814, 14.187, 4.005),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.55e-05, 1.57e-08, 0.0, 0.0),
    6: (0.0, -3.66e-03, 2.77e-04, -6.32e-06, -1.69e-07),
    7: (0.0, -3.79e-03, 3.93e-04, -1.45e-05, 0.0),
    11: (0.0, -6.8e-04, 2.1e-06, 0.0, 0.0),
    12: (0.0, 2.44e-03, 9.11e-06, 0.0, 0.0),
    14: (0.0, 3.09e-03, 2.1e-04, 1.12e-04, 0.0),
    15: (0.0, 1.51e-04, 1.6e-05, -2.38e-07, 0.0),
    16: (0.0, 6.25e-05, 4.98e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d14, d16):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (15.7575, 0.4, (1.8467, 23.8)),  # 1
        (11.3, 2.4, (1.6226, 58.19)),
        (-120.565, d3, None),
        (-78.1193, 0.3, (1.8348, 42.73)),
        (5.2385, 1.8, None),  # 5
        (-35.8816, 0.6, (1.5311, 55.9)),
        (7.4375, 0.2, None),
        (7.6077, 1.0, (1.946, 17.98)),
        (17.475, d9, None),
        (INF, -0.2, None),  # 10: stop
        (3.7732, 2.0, (1.5891, 61.24)),
        (-8.8998, 0.2, None),
        (149.9138, 1.0, (1.6349, 23.96)),
        (4.8199, d14, None),
        (19.3, 1.4, (1.5311, 55.9)),  # 15
        (-52.098, d16, None),
        (INF, 0.5, (1.5168, 63.88)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10156707B2/example-5")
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

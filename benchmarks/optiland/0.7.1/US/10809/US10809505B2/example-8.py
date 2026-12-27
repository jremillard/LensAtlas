"""US10809505B2/example-8: zoom lens, 8 elements, 3.43 to 13.72 mm, f/2.86 to 4.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d12, d14
    1: (3.43, 2.86, 58.35, 23.62, 2.4, 3.8),
    2: (6.86, 3.83, None, 10.01, 5.05, 6.87),
    3: (13.72, 4.55, None, 1.5, 17.21, 3.8),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 4.35939e-04, -7.45935e-06, 4.4285e-08, 0.0),
    4: (0.0, 1.70613e-04, -2.51674e-06, -2.21655e-07, 2.75944e-09),
    8: (0.0, -1.32021e-04, 7.14849e-07, 0.0, 0.0),
    9: (0.0, 1.52985e-04, 1.41879e-06, 0.0, 0.0),
    13: (0.0, -2.25996e-03, 6.34913e-05, 0.0, 0.0),
    14: (0.0, -2.72435e-03, 5.56598e-05, 0.0, 0.0),
    15: (0.0, 7.7435e-04, -2.83005e-06, 0.0, 0.0),
    16: (0.0, 1.66781e-03, -1.33649e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (23.542, 1.4, (1.8515, 40.78)),  # 1
        (10.0, 6.46, None),
        (-25.27, 1.4, (1.58313, 59.38)),
        (8.7, 3.48, None),
        (17.547, 1.86, (1.92286, 18.9)),  # 5
        (38.166, d6, None),
        (INF, 0.5, None),  # 7: stop
        (8.002, 2.81, (1.7432, 49.34)),
        (-64.968, 1.51, None),
        (53.322, 0.85, (1.90366, 31.32)),  # 10
        (5.167, 2.5, (1.497, 81.61)),
        (-13.919, d12, None),
        (10.225, 0.85, (1.53071, 55.69)),
        (6.02, d14, None),
        (10.679, 2.19, (1.53071, 55.69)),  # 15
        (-48.044, 1.5, None),
        (INF, 1.3, (1.51633, 64.14)),
        (INF, 0.51, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.53, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10809505B2/example-8")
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

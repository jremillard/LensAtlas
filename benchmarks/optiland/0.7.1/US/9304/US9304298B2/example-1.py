"""US9304298B2/example-1: zoom lens, 10 elements, 3.91 to 18.8 mm, f/4.01 to 5.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d12, d13, d18, d20
    1: (3.91, 4.01, 44.785, 0.5, 9.26, 5.76, 1.68, 1.44),
    2: (8.54, 5.09, None, 4.11, 5.65, 2.26, 3.14, 3.48),
    3: (18.8, 5.85, None, 8.76, 1.0, 0.9, 4.36, 3.62),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -1.33845e-04, -4.38033e-06, 1.74779e-07, -3.45325e-09),
    6: (0.0, 1.78647e-04, -3.90166e-06, 1.64975e-07, -3.15774e-09),
    7: (0.0, 9.30133e-04, -7.5514e-05, -8.82412e-07, 9.03479e-08),
    8: (0.0, -9.10768e-04, 5.68096e-05, -6.37103e-06, -5.42047e-07),
    11: (0.0, -2.15456e-03, 7.25939e-05, 9.43097e-06, -3.99105e-07),
    12: (0.0, -1.12076e-03, 7.36307e-06, 7.46212e-06, 0.0),
    14: (0.0, -5.52046e-04, -1.13281e-05, 0.0, 0.0),
    15: (0.0, 8.27756e-04, -1.59393e-05, 7.53204e-07, 0.0),
    18: (0.0, -1.13944e-03, 5.39936e-05, -1.12183e-05, 0.0),
    19: (0.0, -2.80342e-03, 2.05341e-04, 0.0, 0.0),
    20: (0.0, -2.22654e-03, 1.32701e-04, 0.0, 0.0),
    21: (0.0, -6.73442e-05, 0.0, 0.0, 0.0),
    22: (0.0, -1.11186e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d12, d13, d18, d20):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (5868.194, 0.5, (2.001, 29.13)),  # 1
        (9.944, 2.15, None),
        (INF, 8.1, (1.92286, 20.88)),
        (INF, 0.15, None),
        (11.221, 2.85, (1.61881, 63.85)),  # 5
        (-11.727, d6, None),
        (-29.21, 0.5, (1.7703, 47.4)),
        (4.583, 1.25, None),
        (-40.857, 0.6, (1.6968, 55.53)),
        (11.727, 0.2, None),  # 10
        (7.066, 1.38, (1.80486, 24.74)),
        (224.805, d12, None),
        (INF, d13, None),  # 13: stop
        (5.477, 2.81, (1.61881, 63.85)),
        (-13.884, 1.98, None),  # 15
        (13.769, 0.4, (2.001, 29.13)),
        (3.058, 2.95, (1.5067, 70.48)),
        (-27.236, d18, None),
        (-19.053, 0.6, (1.53071, 55.69)),
        (5.481, d20, None),  # 20
        (12.24, 2.9, (1.53071, 55.69)),
        (-9.81, 0.6, None),
        (INF, 0.8, (1.51633, 64.14)),
        (INF, 2.17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9304298B2/example-1")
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

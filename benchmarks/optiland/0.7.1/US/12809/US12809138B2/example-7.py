"""US12809138B2/example-7: zoom lens, 11 elements, 20.6 to 39 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d7, d17, d21
    1: (20.6, 4.1, 46.4, 18.11, 1.79, 2.0),
    2: (28.4, 4.1, None, 9.58, 1.0, 11.32),
    3: (39.0, 4.1, None, 1.05, 2.86, 18.0),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (0.0, -5.16959e-05, -1.53463e-07, -3.31876e-09),
    17: (0.0, 3.33206e-05, -2.05294e-07, -1.88875e-09),
    20: (0.0, -3.57991e-05, -1.41049e-07, -1.54522e-09),
    21: (0.0, -4.36025e-05, -1.02183e-07, -4.60803e-10),
}  # fmt: skip


def rows(d7, d17, d21):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 1.5, None),  # 1
        (49.839, 1.4, (1.7725, 49.6)),
        (17.865, 9.7, None),
        (-74.024, 1.1, (1.59282, 68.6)),
        (26.453, 2.18, None),  # 5
        (28.144, 5.42, (1.8061, 33.3)),
        (155.531, d7, None),
        (24.363, 3.01, (1.72916, 54.7)),
        (133.32, 2.61, None),
        (INF, 2.0, None),  # 10: stop
        (42.759, 1.0, (1.76634, 35.8)),
        (11.137, 5.77, (1.72916, 54.7)),
        (-107.618, 2.85, None),
        (-20.935, 1.0, (1.53172, 48.8)),
        (38.508, 0.15, None),  # 15
        (29.415, 7.0, (1.497, 81.5)),
        (-16.643, d17, None),
        (26.091, 0.8, (1.60342, 38)),
        (16.431, 9.3, None),
        (-50.394, 2.4, (1.5311, 55.9)),  # 20
        (-1001.831, d21, None),
        (-200.0, 3.26, (1.90065, 31.6)),
        (-61.168, 12.68, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12809138B2/example-7")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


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
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

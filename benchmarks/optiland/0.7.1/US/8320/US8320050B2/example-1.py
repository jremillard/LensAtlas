"""US8320050B2/example-1: zoom lens, 12 elements, 17.64 to 39.05 mm, f/2.64 to 4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d8, d13, d17, d22
    1: (17.64, 2.64, 50.8, 17.73, 1.24, 11.79, 39.97),
    2: (23.0, 3.04, 43.25, 9.75, 1.26, 8.5, 48.7),
    3: (39.05, 4.1, 28.99, 1.06, 5.84, 0.92, 64.95),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.573958, -3.31917e-06, -2.25126e-08, -3.99746e-11, 0.0),
    3: (0.0, -1.96859e-06, -1.73017e-08, 5.23762e-11, -1.1522e-15),
    7: (0.0, 3.98392e-06, 7.81336e-09, -6.88826e-11, 0.0),
    20: (0.0, -1.71627e-05, -1.36689e-08, -3.49811e-11, 3.08747e-13),
}  # fmt: skip


def rows(d8, d13, d17, d22):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (85.814, 3.5, (1.58313, 59.4)),  # 1
        (12.15, 12.84, None),
        (82.577, 1.07, (1.83481, 42.7)),
        (24.728, 1.76, None),
        (24.951, 7.72, (1.64769, 33.8)),  # 5
        (-84.939, 4.7, None),
        (-48.11, 1.8, (1.741, 52.6)),
        (791.37, d8, None),
        (31.901, 0.89, (1.90366, 31.3)),
        (19.866, 5.77, (1.497, 81.5)),  # 10
        (-50.208, 0.15, None),
        (37.448, 2.95, (1.6779, 55.3)),
        (-166.162, d13, None),
        (INF, 1.46, None),  # 14: stop
        (-55.849, 0.9, (1.60311, 60.6)),  # 15
        (19.715, 1.73, (1.80809, 22.8)),
        (26.931, d17, None),
        (21.636, 6.77, (1.59282, 68.6)),
        (-31.62, 0.2, None),
        (-76.613, 0.84, (1.854, 40.4)),  # 20
        (16.324, 8.88, (1.48749, 70.2)),
        (-37.172, d22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8320050B2/example-1")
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

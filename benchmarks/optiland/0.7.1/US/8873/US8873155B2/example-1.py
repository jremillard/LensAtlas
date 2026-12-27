"""US8873155B2/example-1: zoom lens, 11 elements, 6.24 to 29.89 mm, f/1.75 to 2.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d17, d20
    1: (6.24, 1.75, 37.26, 0.29, 19.29, 3.68, 5.82),
    2: (13.68, 2.16, None, 8.61, 6.77, 4.67, 8.9),
    3: (29.89, 2.84, None, 17.34, 2.5, 15.87, 6.74),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.426209, -2.04663e-04, -2.18028e-06, -7.37121e-08, 2.71327e-09),
    12: (0.0, 8.02434e-05, -3.85411e-06, 1.39289e-07, 0.0),
    13: (-0.12346, 4.96525e-05, -6.32488e-08, 1.8414e-07, 1.61498e-09),
}  # fmt: skip


def rows(d3, d9, d17, d20):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (25.017, 1.2, (1.95906, 17.5)),  # 1
        (18.42, 5.11, (1.83481, 42.7)),
        (63.744, d3, None),
        (31.426, 0.9, (1.883, 40.8)),
        (7.979, 5.44, None),  # 5
        (-35.773, 0.7, (1.713, 53.9)),
        (21.04, 0.89, None),
        (16.642, 1.74, (2.00272, 19.3)),
        (40.798, d9, None),
        (INF, 0.8, None),  # 10: stop
        (11.21, 3.05, (1.6935, 53.2)),
        (-24.997, 0.2, None),
        (13.695, 2.25, (1.4971, 81.6)),
        (-68.097, 0.6, (1.69895, 30.1)),
        (7.74, 1.99, None),  # 15
        (-12.068, 1.25, (1.59522, 67.7)),
        (-8.906, d17, None),
        (17.981, 3.06, (1.91082, 35.3)),
        (-21.166, 0.6, (1.92286, 18.9)),
        (61.333, d20, None),  # 20
        (INF, 1.1, (1.51633, 64.1)),
        (INF, 0.6, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8873155B2/example-1")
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
    # From surface 20, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[19:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

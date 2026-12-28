"""US11009677B2/embodiment-1: zoom lens, 12 elements, 5.34 to 114.77 mm, f/1.65 to 3.71. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d14, d20, d22
    1: (5.34, 1.65, 36.86, 0.6, 31.04, 9.92, 3.58, 2.38),
    2: (43.72, 3.3, 5.23, 24.8, 6.85, 2.4, 7.03, 6.45),
    3: (114.77, 3.71, 2.0, 30.84, 0.8, 0.6, 2.27, 13.01),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-1.83932, 1.13163e-04, -4.26087e-07, 4.40683e-09, -3.84758e-11),
    19: (1.35935, -3.16271e-04, -2.23477e-06, -2.2502e-07, 0.0),
    20: (0.0, -3.62501e-04, -4.73602e-06, -1.09879e-07, -3.13085e-09),
}  # fmt: skip


def rows(d5, d13, d14, d20, d22):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (59.142, 1.5, (1.85478, 24.8)),  # 1
        (30.477, 6.95, (1.497, 81.5)),
        (719.759, 0.15, None),
        (32.916, 3.84, (1.83481, 42.7)),
        (131.359, d5, None),  # 5
        (93.715, 0.9, (1.91082, 35.3)),
        (9.746, 3.99, None),
        (43.827, 0.7, (1.83481, 42.7)),
        (21.449, 2.51, None),
        (-32.227, 0.65, (1.7725, 49.6)),  # 10
        (38.138, 0.15, None),
        (22.476, 2.28, (1.95906, 17.5)),
        (-370.085, d13, None),
        (INF, d14, None),  # 14: stop
        (10.918, 4.15, (1.6935, 53.2)),  # 15
        (203.15, 4.43, None),
        (8.385, 0.6, (1.95906, 17.5)),
        (5.568, 3.61, None),
        (12.503, 3.4, (1.4971, 81.6)),
        (-15.263, d20, None),  # 20
        (-34.076, 0.5, (1.95375, 32.3)),
        (16.649, d22, None),
        (22.825, 1.99, (2.001, 29.1)),
        (-37.175, 2.58, None),
        (INF, 1.72, (1.51633, 64.1)),  # 25
        (INF, 2.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11009677B2/embodiment-1")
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
    # From surface 24, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[23:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

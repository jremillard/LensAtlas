"""US8169714B2/example-1: zoom lens, 11 elements, 10.2 to 19.6 mm, f/4.08 to 5.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d20
    1: (10.2, 4.08, 49.95, 20.494, 21.136),
    2: (19.6, 5.77, 29.25, 1.5, 34.866),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (328.22, 3.896e-05, -2.457e-07, 8.354e-10, -1.221e-12, 0.0),
    2: (-0.69, -3.169e-05, 1.95e-07, -1.062e-08, 7.114e-11, -3.377e-13),
    4: (0.0, 8.043e-05, 3.713e-07, -4.692e-10, 2.478e-11, 0.0),
    19: (0.0, -8.389e-05, 4.703e-07, -3.63e-09, 1.783e-11, 0.0),
    20: (-0.863, -1.149e-05, -1.448e-07, 3.639e-09, -2.567e-11, 0.0),
}  # fmt: skip


def rows(d6, d20):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (285.432, 2.5, (1.8061, 40.92)),  # 1
        (9.344, 6.995, None),
        (-30.289, 1.9, (1.5831, 59.38)),
        (146.911, 1.0, None),
        (21.72, 3.405, (1.8052, 25.42)),  # 5
        (198.439, d6, None),
        (223.185, 1.94, (1.55, 50)),
        (-40.508, 3.764, None),
        (INF, 1.0, None),  # 9: stop
        (15.538, 2.186, (1.7787, 41.84)),  # 10
        (1391.478, 0.2, None),
        (149.497, 4.062, (1.4875, 70.23)),
        (-29.117, 0.9, (1.9037, 31.32)),
        (14.259, 5.564, (1.497, 81.54)),
        (-21.672, 0.2, None),  # 15
        (-69.876, 3.536, (1.6129, 37)),
        (-10.084, 1.1, (1.883, 40.76)),
        (25.64, 0.364, None),
        (21.011, 5.2, (1.5825, 59.32)),
        (-14.814, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8169714B2/example-1")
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

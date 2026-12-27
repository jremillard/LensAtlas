"""US10502937B2/example-3: zoom lens, 13 elements, 4.12 to 58.297 mm, f/1.48 to 3.01. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d17, d19, d26
    1: (4.12, 1.484, 43.7, 0.604, 35.519, 9.69, 2.297, 6.708, 3.500617),
    2: (14.36, 2.397, None, 20.072, 16.051, 3.553, 5.869, 9.273, 3.500633),
    3: (58.297, 3.013, None, 34.919, 1.204, 1.192, 10.08, 7.423, 3.501277),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, 1.804e-04, -5.7306e-06, 1.2223e-07, -1.3608e-09, 5.585e-12),
    9: (0.0, 9.3568e-05, -5.6706e-06, 1.2598e-07, -1.4641e-09, 6.6486e-12),
    13: (0.0, -1.5444e-06, -3.8162e-07, 7.5409e-09, -1.441e-10, -7.4949e-13),
    14: (0.0, 3.2224e-05, -5.6443e-07, 9.14e-09, -2.2515e-10, 2.2946e-13),
    18: (0.0, -4.6655e-04, 4.0797e-06, 1.1116e-07, -3.0034e-10, -2.9231e-11),
    19: (0.0, -5.5913e-04, -3.7692e-07, 1.5657e-07, 1.9342e-09, -8.2074e-11),
    20: (0.0, 2.4142e-05, -3.4236e-06, 3.9403e-08, -1.0748e-09, 0.0),
    21: (0.0, 1.9598e-04, -2.1474e-06, -7.1613e-09, -3.4423e-10, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d17, d19, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (75.005, 1.4, (1.85478, 24.8)),  # 1
        (35.351, 9.1, (1.497, 81.54)),
        (556.142, 0.15, None),
        (37.613, 5.301, (1.83481, 42.73)),
        (144.781, d5, None),  # 5
        (112.563, 0.8, (1.7725, 49.6)),
        (9.6, 6.939, None),
        (-18.115, 0.8, (1.85135, 40.1)),
        (19.642, 0.973, None),
        (29.276, 3.05, (2.00069, 25.46)),  # 10
        (-40.46, d11, None),
        (INF, d12, None),  # 12: stop
        (19.371, 3.417, (1.8061, 40.88)),
        (-95.803, 1.305, None),
        (17.752, 1.543, (2.00069, 25.46)),  # 15
        (9.05, 4.903, (1.497, 81.54)),
        (-31.352, d17, None),
        (-26.225, 0.9, (1.51633, 64.14)),
        (11.82, d19, None),
        (23.406, 4.507, (1.59201, 67.02)),  # 20
        (-13.918, 0.978, None),
        (31.153, 0.523, (1.92286, 20.88)),
        (8.029, 3.973, (1.90043, 37.37)),
        (56.536, 1.056, None),
        (INF, 0.5, (1.51633, 64.14)),  # 25
        (INF, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10502937B2/example-3")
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
    # From surface 24, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[23:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

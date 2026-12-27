"""US7869136B2/example-12: zoom lens, 17 elements, 4.69 to 93.03 mm, f/2.86 to 5.19. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d6, d14, d23, d27
    1: (4.69, 2.86, 38.75, 1.0, 25.88, 1.59, 4.74),
    2: (20.74, 4.45, None, 18.31, 8.28, 15.17, 8.24),
    3: (93.03, 5.19, None, 36.7, 2.3, 28.07, 1.29),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    14: (0.0, -7.58786e-05, -1.78626e-06, 9.59291e-08, -1.79213e-09, 0.0),
    16: (0.0, -8.77784e-05, -1.01116e-06, 5.6418e-08, -2.23368e-09, 3.59187e-11),
    22: (0.0, -2.17277e-04, 5.36299e-06, -5.28517e-07, 1.1033e-08, -1.3725e-10),
    23: (0.0, -1.09771e-04, 5.91402e-06, -5.0913e-07, 8.38419e-09, -4.36735e-11),
    28: (0.0, 5.50788e-04, -2.06039e-05, -1.13573e-06, 9.85482e-09, 0.0),
    29: (0.0, 9.20668e-04, -1.96459e-05, -2.71973e-06, 5.81147e-08, 0.0),
}  # fmt: skip


def rows(d6, d14, d23, d27):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (58.997, 3.97, (1.497, 81.54)),  # 1
        (2670.495, 0.1, None),
        (39.6, 1.1, (1.92286, 18.9)),
        (25.219, 0.82, (1.63336, 23.36)),
        (28.974, 4.08, (1.73077, 40.51)),  # 5
        (107.166, d6, None),
        (124.41, 1.1, (1.883, 40.76)),
        (8.265, 4.79, None),
        (-46.254, 0.8, (1.883, 40.76)),
        (12.396, 0.01, (1.514, 42.83)),  # 10
        (12.396, 4.87, (1.78472, 25.68)),
        (-12.684, 1.15, None),
        (-11.499, 0.8, (1.7725, 49.6)),
        (-171.588, d14, None),
        (INF, 1.3, None),  # 15: stop
        (10.743, 4.93, (1.58913, 61.14)),
        (-78.051, 0.1, None),
        (28.041, 2.77, (1.84666, 23.78)),
        (10.358, 1.42, None),
        (13.095, 3.12, (1.497, 81.54)),  # 20
        (-36.985, 0.64, None),
        (83.838, 1.36, (1.53071, 55.69)),
        (44.687, d23, None),
        (19.13, 2.68, (1.497, 81.54)),
        (-119.09, 0.01, (1.514, 42.83)),  # 25
        (-119.09, 0.82, (1.804, 46.57)),
        (76.031, d27, None),
        (147.374, 1.63, (1.53071, 55.69)),
        (-67.939, 1.09, None),
        (INF, 4.0, (1.5168, 64.2)),  # 30
        (INF, 0.99, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7869136B2/example-12")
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
    # From surface 29, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[28:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

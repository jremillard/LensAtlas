"""US7692872B2/example-9: zoom lens, 10 elements, 5.12 to 48.78 mm, f/3.31 to 5.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d15, d17
    1: (5.12, 3.31, 39.87, 0.2, 16.21, 3.58, 3.7),
    2: (8.8, 4.22, 23.565, 3.69, 11.97, 8.13, 3.35),
    3: (15.86, 5.07, 13.47, 8.52, 8.29, 12.29, 3.58),
    4: (28.09, 5.79, 7.79, 13.22, 5.34, 15.58, 3.47),
    5: (48.78, 5.98, 4.53, 17.06, 1.28, 16.39, 3.35),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 6.29279e-06, 8.10385e-10, -8.17382e-11, 3.01198e-13),
    6: (0.487, 7.46193e-05, 7.43989e-06, -3.77797e-07, 5.21077e-09),
    9: (-2.956, -3.42179e-04, 1.31938e-09, -7.1939e-09, -3.76676e-09),
    11: (0.984, -1.22535e-03, -3.59267e-05, -2.57618e-06, -2.81953e-08),
    12: (-9.994, 3.06117e-04, 4.59705e-06, -1.85219e-06, 2.64829e-07),
    16: (0.0, 6.74779e-05, -8.77704e-07, 0.0, 0.0),
    17: (0.0, 8.71693e-05, -3.04534e-06, 3.89734e-08, 0.0),
}  # fmt: skip


def rows(d3, d9, d15, d17):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (25.88, 0.8, (2.0017, 20.64)),  # 1
        (17.671, 3.62, (1.7725, 49.6)),
        (-164.365, d3, None),
        (-180.336, 0.6, (1.83215, 52.64)),
        (6.048, 0.24, (1.63494, 23.22)),  # 5
        (7.067, 2.71, None),
        (-91.586, 1.36, (2.10225, 16.79)),
        (-23.544, 0.7, (1.83481, 42.71)),
        (195.656, d9, None),
        (INF, 0.3, None),  # 10: stop
        (5.583, 2.38, (1.6935, 53.21)),
        (-19.917, 0.1, None),
        (5.59, 1.46, (1.497, 81.54)),
        (28.691, 0.7, (2.0033, 28.27)),
        (3.526, d15, None),  # 15
        (23.217, 2.63, (1.76802, 49.24)),
        (-18.513, d17, None),
        (INF, 0.4, (1.54771, 62.84)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),  # 20
        (INF, 0.4, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7692872B2/example-9")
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
    # From surface 17, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[16:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

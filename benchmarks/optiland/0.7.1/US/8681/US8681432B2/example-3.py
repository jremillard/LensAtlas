"""US8681432B2/example-3: zoom lens, 10 elements, 18.15 to 68.98 mm, f/3.01 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d3, d9, d17, d19
    1: (18.15, 3.01, 33.4, 3.51, 24.23, 19.7, 6.04),
    2: (35.01, 4.21, 21.23, 11.6, 10.21, 35.26, 3.17),
    3: (68.98, 6.0, 11.15, 28.63, 0.29, 45.34, 6.52),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.664673, -2.66584e-05, -1.11672e-07, 2.13129e-09, -6.68542e-11),
    11: (27263400000.0, 9.35359e-05, -1.27741e-06, 0.0, 0.0),
    12: (5.41428, 3.27539e-06, -1.4223e-06, -1.04263e-08, 0.0),
    18: (0.0, 2.71294e-06, -1.23055e-09, 5.69183e-11, -1.66408e-13),
}  # fmt: skip


def rows(d3, d9, d17, d19):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (54.83, 1.85, (1.84666, 23.8)),  # 1
        (39.339, 5.95, (1.7725, 49.6)),
        (232.979, d3, None),
        (500.821, 1.62, (1.883, 40.8)),
        (16.315, 7.9, None),  # 5
        (-61.217, 1.22, (1.6968, 55.5)),
        (40.459, 0.44, None),
        (29.325, 4.42, (1.84666, 23.8)),
        (-3565.265, d9, None),
        (17.394, 4.73, (1.7725, 49.6)),  # 10
        (INF, 0.12, None),
        (22.023, 3.81, (1.854, 40.4)),
        (-74.918, 0.58, (1.78472, 25.7)),
        (11.228, 1.76, None),
        (-57.54, 2.47, (1.56907, 71.3)),  # 15
        (-24.163, 1.16, None),
        (INF, d17, None),  # 17: stop
        (84.311, 4.19, (1.6779, 55.3)),
        (-89.71, d19, None),
        (INF, 2.3, (1.51633, 64.1)),  # 20
        (INF, 1.47, (1.51633, 64.1)),
        (INF, 0.69, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8681432B2/example-3")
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

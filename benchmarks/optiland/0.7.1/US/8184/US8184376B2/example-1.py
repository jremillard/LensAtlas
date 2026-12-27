"""US8184376B2/example-1: zoom lens, 6 elements, 4.63 to 16.22 mm, f/2.87 to 6.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d9, d13
    1: (4.63, 2.87, 39.935, 12.7, 2.5, 2.86),
    2: (7.32, 3.59, None, 6.97, 5.36, 2.7),
    3: (16.22, 6.01, None, 1.6, 14.4, 2.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 8.63164e-04, -1.44594e-05, -1.79441e-07, 6.44702e-09),
    2: (0.604, 3.55946e-04, 8.82553e-06, -1.63344e-06, -4.0367e-08),
    6: (-2.032, 9.55124e-04, -3.47908e-05, -1.61349e-05, -2.39598e-06),
    7: (0.0, -1.90243e-04, 5.16487e-05, -3.86916e-05, 0.0),
    13: (-4.289, -3.77823e-04, 6.57896e-06, -1.39603e-07, 0.0),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (-75.732, 0.8, (1.8061, 40.92)),  # 1
        (6.159, 2.19, None),
        (8.286, 1.26, (1.92286, 18.9)),
        (12.932, d4, None),
        (INF, 0.0, None),  # 5: stop
        (4.218, 1.58, (1.58313, 59.38)),
        (-11.614, 0.1, None),
        (6.02, 1.5, (1.92286, 18.9)),
        (2.854, d9, None),
        (-10.0, 0.8, (1.52542, 55.78)),  # 10
        (-12.633, 0.1, None),
        (1570.615, 1.68, (1.52542, 55.78)),
        (-7.877, d13, None),
        (INF, 0.5, (1.54771, 62.84)),
        (INF, 0.5, None),  # 15
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8184376B2/example-1")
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
    # From surface 13, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[12:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

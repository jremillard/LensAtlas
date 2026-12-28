"""US8351128B2/example-1: zoom lens, 6 elements, 5.19 to 16.51 mm, f/2.88 to 5.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d11
    1: (5.19, 2.88, 33.21, 13.24, 5.34),
    2: (12.73, 4.47, 16.92, 3.17, 12.79),
    3: (20.28, 6.1, 10.82, 0.59, 20.23),
    4: (8.96, 3.67, 21.33, 6.09, 9.06),
    5: (16.51, 5.29, 13.21, 1.58, 16.51),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-62.5496, -3.2633e-04, 1.21318e-05, -1.15618e-07, 2.90934e-10),
    2: (-2.98511, 1.55377e-03, -1.45275e-05, 4.52973e-07, 1.66565e-08),
    6: (-0.899768, 1.19553e-03, 1.35242e-05, 4.22012e-06, -1.90053e-07),
}  # fmt: skip


def rows(d4, d11):
    """Surfaces 1 to 15: radius, thickness, (index, Abbe number)."""
    return [
        (18.709, 1.1, (1.84954, 40.1)),  # 1
        (4.538, 1.77, None),
        (7.172, 1.9, (1.92286, 18.9)),
        (10.392, d4, None),
        (INF, -0.3, None),  # 5: stop
        (4.015, 1.7, (1.84954, 40.1)),
        (14.802, 0.5, (1.80809, 22.8)),
        (3.345, 0.68, None),
        (9.704, 1.05, (1.7725, 49.6)),
        (-25.626, 0.1, None),  # 10
        (INF, d11, None),
        (36.473, 1.4, (1.60311, 60.6)),
        (-24.994, 2.97, None),
        (INF, 1.0, (1.51633, 64.1)),
        (INF, 0.5, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8351128B2/example-1")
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
    # From surface 13, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[12:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

"""US9274325B2/example-1: zoom lens, 17 elements, 56.6 to 195 mm, f/4.5 to 6.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d10, d23, d29
    1: (56.6, 4.5, 13.57, 1.4, 15.35, 2.0, 15.0),
    2: (134.0, 5.7, 5.82, 26.09, 4.17, 4.54, 25.68),
    3: (195.0, 6.45, 4.01, 34.14, 0.8, 2.1, 38.08),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    17: (0.0, -7.4698e-05, 6.83135e-07, 6.66992e-09, -5.06108e-11, -9.57784e-14),
    18: (0.0, 4.14298e-05, 1.13094e-06, 6.67895e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d10, d23, d29):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (47.579, 3.0, (1.48749, 70.2)),  # 1
        (187.623, 0.2, None),
        (72.401, 1.5, (1.8061, 40.9)),
        (32.025, 5.2, (1.48749, 70.2)),
        (-270.27, d5, None),  # 5
        (-108.486, 0.9, (1.72, 50.2)),
        (16.905, 2.7, (1.84666, 23.9)),
        (41.931, 2.01, None),
        (-34.559, 0.9, (1.7725, 49.6)),
        (270.27, d10, None),  # 10
        (21.716, 3.6, (1.66672, 48.3)),
        (-147.608, 1.9, None),
        (16.044, 5.0, (1.497, 81.5)),
        (-65.374, 0.9, (1.84666, 23.9)),
        (32.233, 2.9, None),  # 15
        (INF, 3.1, None),  # 16: stop
        (98.001, 2.2, (1.58313, 59.4)),
        (5000.0, 3.5, None),
        (-74.987, 1.5, (1.8061, 33.3)),
        (-18.582, 0.6, (1.6935, 53.2)),  # 20
        (24.83, 3.0, None),
        (18.004, 2.8, (1.48749, 70.2)),
        (-32.642, d23, None),
        (258.313, 0.6, (1.6968, 55.5)),
        (11.294, 2.0, (1.54072, 47.2)),  # 25
        (29.836, 12.63, None),
        (-28.543, 3.3, (1.762, 40.1)),
        (-13.619, 1.0, (1.51633, 64.1)),
        (-72.548, d29, None),
        (INF, 1.7, (1.544, 60)),  # 30
        (INF, 1.6, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9274325B2/example-1")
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
    # From surface 29, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[28:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

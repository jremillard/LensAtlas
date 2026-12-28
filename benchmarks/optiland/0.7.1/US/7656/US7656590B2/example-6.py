"""US7656590B2/example-6: zoom lens, 7 elements, 8.08 to 23.26 mm, f/2.87 to 5.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4

POSITIONS = {  # focal length, F-number, half field, d3, d9, d11, d13
    1: (8.08, 2.87, 30.685, 14.0, 1.15, 2.51, 4.48),
    2: (10.34, 3.32, 23.91, 10.62, 4.22, 2.2, 3.74),
    3: (13.41, 3.9, 18.49, 7.52, 6.96, 2.46, 3.12),
    4: (17.93, 4.7, 13.97, 4.61, 10.08, 2.98, 2.57),
    5: (23.26, 5.61, 10.895, 2.5, 12.89, 3.95, 2.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (8.816, -4.13122e-04, 2.62067e-05, -5.70488e-07, 4.91698e-09),
    3: (9.676, -7.27584e-04, 2.58033e-05, -5.21907e-07, -1.06649e-09),
    5: (-1.245, 7.19784e-04, -1.53107e-05, 3.19896e-06, 0.0),
    6: (0.0, 5.311e-04, -2.86233e-05, 3.81056e-06, 0.0),
    11: (0.0, 1.07531e-04, -9.60733e-07, -7.21707e-07, 1.57456e-08),
    13: (-0.56, 2.26496e-04, -1.07789e-05, 4.12967e-07, -3.58833e-09),
}  # fmt: skip


def rows(d3, d9, d11, d13):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (-33.739, 0.8, (1.58313, 59.38)),  # 1
        (13.645, 0.67, (1.63494, 23.22)),
        (19.343, d3, None),
        (INF, 0.0, None),  # 4: stop
        (5.01, 1.44, (1.83481, 42.71)),  # 5
        (-69.498, 0.15, None),
        (11.772, 1.1, (1.83481, 42.71)),
        (-614.613, 0.5, (1.80518, 25.42)),
        (3.408, d9, None),
        (212.094, 0.8, (1.52542, 55.78)),  # 10
        (24.454, d11, None),
        (103.939, 2.11, (1.7432, 49.34)),
        (-10.38, d13, None),
        (INF, 0.5, (1.54771, 62.84)),
        (INF, 0.5, None),  # 15
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7656590B2/example-6")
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

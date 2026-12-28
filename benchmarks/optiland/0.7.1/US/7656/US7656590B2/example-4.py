"""US7656590B2/example-4: zoom lens, 7 elements, 8.16 to 23.5 mm, f/2.88 to 5.67. Optiland 0.7.1.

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
    1: (8.16, 2.88, 30.48, 13.45, 1.51, 2.5, 4.02),
    2: (10.44, 3.36, 23.64, 10.38, 4.03, 2.78, 3.28),
    3: (13.55, 3.91, 18.22, 7.12, 6.73, 2.76, 2.85),
    4: (18.12, 4.77, 13.745, 4.57, 9.17, 4.05, 2.25),
    5: (23.5, 5.67, 10.69, 2.4, 11.92, 4.98, 2.06),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.051, 5.07602e-06, 1.30112e-05, -2.87458e-07, 2.32505e-09),
    3: (26.006, -2.3513e-04, 1.12544e-05, -1.09983e-07, -4.61435e-09),
    5: (-1.634, -9.1699e-05, -1.18179e-04, 1.12848e-05, -2.01021e-06),
    6: (-37.172, -7.71139e-04, -1.00279e-04, 5.88476e-06, -1.42926e-06),
    11: (0.0, 2.19655e-04, 2.87695e-06, -1.81203e-06, 4.76216e-08),
    13: (-2.283, -1.17618e-04, -2.42901e-08, 6.63928e-08, 1.33e-09),
}  # fmt: skip


def rows(d3, d9, d11, d13):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (-18.911, 0.8, (1.58313, 59.38)),  # 1
        (12.725, 0.8, (1.63494, 23.22)),
        (30.29, d3, None),
        (INF, 0.0, None),  # 4: stop
        (6.081, 1.6, (1.7432, 49.34)),  # 5
        (-22.773, 0.15, None),
        (10.604, 1.69, (1.83481, 42.71)),
        (134.114, 0.52, (1.80518, 25.42)),
        (3.704, d9, None),
        (56.233, 0.8, (1.52542, 55.78)),  # 10
        (17.069, d11, None),
        (134.146, 2.18, (1.8061, 40.92)),
        (-10.349, d13, None),
        (INF, 0.5, (1.54771, 62.84)),
        (INF, 0.5, None),  # 15
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7656590B2/example-4")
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

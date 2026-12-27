"""US7643224B2/example-2: zoom lens, 8 elements, 5.1 to 47.14 mm, f/6.65 to 11. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d3, d8, d13, d15
    1: (5.1, 6.65, 39.465, 0.3, 9.05, 0.7, 7.44),
    2: (16.99, 10.27, None, 4.68, 3.13, 6.46, 10.92),
    3: (23.0, 10.54, None, 6.82, 2.34, 7.61, 10.68),
    4: (47.14, 11.0, None, 10.75, 0.4, 12.59, 3.53),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.06323e-05, 6.50107e-08, 0.0, 0.0),
    4: (0.0, 1.10959e-03, -3.98151e-05, 7.08345e-07, -4.95015e-09),
    5: (0.0, 2.1033e-03, 8.27618e-05, -1.28187e-07, -4.93739e-09),
    8: (0.0, -1.87704e-03, -1.17134e-05, 1.1753e-06, -5.48632e-09),
    10: (0.0, -8e-04, -1.41957e-04, -4.29901e-06, -6.98073e-08),
    11: (0.0, 4.4918e-03, 6.86008e-07, 3.45136e-06, -2.94729e-08),
    13: (0.0, 7.51152e-04, 3.774e-04, 0.0, 0.0),
    15: (0.0, 3e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d8, d13, d15):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (14.588, 0.4, (1.94595, 17.98)),  # 1
        (11.065, 3.5, (1.7725, 49.6)),
        (217.453, d3, None),
        (-64.965, 0.4, (1.83481, 42.71)),
        (6.264, 1.52, None),  # 5
        (16.179, 1.4, (2.11764, 16.79)),
        (-32.931, 0.4, (1.83481, 42.71)),
        (6.538, d8, None),
        (INF, 0.3, None),  # 9: stop
        (2.82, 1.2, (1.497, 81.54)),  # 10
        (-28.531, 0.1, None),
        (3.539, 0.4, (2.0017, 20.64)),
        (2.472, d13, None),
        (-9.573, 1.4, (1.7725, 49.6)),
        (-6.332, d15, None),  # 15
        (INF, 0.4, (1.54771, 62.84)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7643224B2/example-2")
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
    # From surface 15, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[14:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

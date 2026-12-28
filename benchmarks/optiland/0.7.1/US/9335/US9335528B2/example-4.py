"""US9335528B2/example-4: zoom lens, 13 elements, 4.71 to 131.62 mm, f/3.38 to 7.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d11, d20, d23, d26
    1: (4.71, 3.38, 35.27, 0.52, 27.41, 1.7, 4.36, 7.71),
    2: (7.28, 3.7, 27.06, 4.12, 18.97, 2.11, 4.98, 10.14),
    3: (15.24, 4.32, 14.27, 12.04, 10.49, 3.33, 5.88, 14.9),
    4: (71.19, 5.67, 3.12, 26.45, 2.07, 10.67, 9.13, 15.18),
    5: (131.62, 7.1, 1.69, 29.06, 0.9, 10.32, 18.79, 5.77),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-0.222323, 2.15637e-04, -1.68855e-06, -1.73831e-07),
    14: (-520.277, 6.42911e-04, -2.18219e-05, 0.0),
    18: (-0.92519, 1.11005e-03, -4.5265e-05, -4.69699e-06),
    19: (0.0, 2.96495e-04, -5.37697e-05, -3.43529e-06),
}  # fmt: skip


def rows(d5, d11, d20, d23, d26):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (39.003, 0.9, (1.84666, 23.9)),  # 1
        (26.853, 3.8, (1.497, 81.5)),
        (-1393.836, 0.05, None),
        (27.837, 2.2, (1.60311, 60.6)),
        (76.987, d5, None),  # 5
        (105.756, 0.45, (1.83481, 42.7)),
        (6.113, 3.8, None),
        (-21.15, 0.35, (1.83481, 42.7)),
        (21.15, 0.05, None),
        (12.889, 1.7, (1.95906, 17.5)),  # 10
        (134.196, d11, None),
        (INF, -0.5, None),
        (7.316, 2.1, (1.4971, 81.6)),
        (-84.419, 1.34, None),
        (INF, 0.76, None),  # 15: stop
        (8.199, 0.4, (1.84666, 23.9)),
        (5.087, 0.42, None),
        (8.531, 2.2, (1.4971, 81.6)),
        (-109.04, 0.0, None),
        (INF, d20, None),  # 20
        (-22.631, 0.4, (1.7725, 49.6)),
        (7.467, 1.35, (1.69895, 30.1)),
        (756.603, d23, None),
        (24.27, 2.9, (1.83481, 42.7)),
        (-12.844, 0.4, (1.92286, 18.9)),  # 25
        (-33.181, d26, None),
        (INF, 1.0, (1.51633, 64.1)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9335528B2/example-4")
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
    # From surface 26, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[25:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

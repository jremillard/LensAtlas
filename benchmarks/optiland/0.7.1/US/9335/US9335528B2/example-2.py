"""US9335528B2/example-2: zoom lens, 13 elements, 4.36 to 131.64 mm, f/3.22 to 7.1. Optiland 0.7.1.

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
    1: (4.36, 3.22, 37.41, 0.38, 25.11, 1.75, 2.33, 6.18),
    2: (6.97, 3.67, 28.1, 4.02, 16.95, 1.7, 2.61, 9.11),
    3: (15.56, 4.61, 13.99, 12.04, 8.99, 2.06, 2.85, 14.86),
    4: (69.89, 5.74, 3.17, 26.84, 1.9, 6.96, 9.19, 13.07),
    5: (131.64, 7.1, 1.69, 29.52, 0.9, 6.29, 19.03, 3.64),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-0.403252, 1.24062e-04, -7.75484e-06, -5.6811e-07),
    14: (-441.432, 3.35069e-04, -2.8763e-05, 0.0),
    18: (-0.519192, 1.21163e-03, -7.90248e-05, 7.55341e-07),
    19: (0.0, 7.00885e-04, -6.25617e-05, -1.54134e-07),
}  # fmt: skip


def rows(d5, d11, d20, d23, d26):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (38.868, 0.9, (1.84666, 23.9)),  # 1
        (26.679, 3.6, (1.497, 81.5)),
        (-2720.515, 0.05, None),
        (28.174, 2.2, (1.60311, 60.6)),
        (83.192, d5, None),  # 5
        (82.613, 0.45, (1.83481, 42.7)),
        (5.873, 3.8, None),
        (-20.425, 0.35, (1.83481, 42.7)),
        (20.425, 0.05, None),
        (12.635, 1.7, (1.95906, 17.5)),  # 10
        (101.842, d11, None),
        (INF, -0.5, None),
        (7.002, 2.1, (1.4971, 81.6)),
        (-59.115, 1.34, None),
        (INF, 0.76, None),  # 15: stop
        (8.034, 0.4, (1.84666, 23.9)),
        (5.135, 0.42, None),
        (8.027, 2.2, (1.4971, 81.6)),
        (-59.754, 0.0, None),
        (INF, d20, None),  # 20
        (-23.576, 0.4, (1.7725, 49.6)),
        (6.762, 1.35, (1.69895, 30.1)),
        (37.986, d23, None),
        (19.904, 2.9, (1.83481, 42.7)),
        (-13.939, 0.4, (1.92286, 18.9)),  # 25
        (-41.146, d26, None),
        (INF, 1.0, (1.51633, 64.1)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9335528B2/example-2")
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

"""US9335528B2/example-1: zoom lens, 13 elements, 4.63 to 131.62 mm, f/3.29 to 7.1. Optiland 0.7.1.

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
    1: (4.63, 3.29, 35.73, 0.57, 26.4, 1.75, 2.47, 7.16),
    2: (7.35, 3.74, 26.84, 4.12, 18.0, 1.7, 2.83, 10.17),
    3: (16.24, 4.66, 13.42, 12.01, 9.66, 2.08, 3.12, 15.95),
    4: (70.86, 5.71, 3.13, 26.53, 1.94, 7.16, 9.72, 13.1),
    5: (131.62, 7.1, 1.69, 29.17, 0.9, 6.52, 19.37, 3.65),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-0.288215, 1.28893e-06, -6.29316e-06, -5.63728e-07),
    14: (1961.07, 3.61806e-04, -2.68335e-05, 0.0),
    18: (-1.14104, 1.02915e-03, -4.2235e-05, -2.1843e-08),
    19: (0.0, 5.50949e-04, -3.75122e-05, -3.14285e-07),
}  # fmt: skip


def rows(d5, d11, d20, d23, d26):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (40.488, 0.9, (1.84666, 23.9)),  # 1
        (27.413, 3.48, (1.497, 81.5)),
        (-1396.007, 0.05, None),
        (27.911, 2.09, (1.60311, 60.6)),
        (86.272, d5, None),  # 5
        (154.261, 0.45, (1.83481, 42.7)),
        (6.269, 3.65, None),
        (-21.815, 0.35, (1.83481, 42.7)),
        (21.815, 0.05, None),
        (13.237, 1.7, (1.95906, 17.5)),  # 10
        (106.482, d11, None),
        (INF, -0.5, None),
        (7.234, 2.1, (1.4971, 81.6)),
        (-199.138, 1.34, None),
        (INF, 0.76, None),  # 15: stop
        (8.18, 0.4, (1.84666, 23.9)),
        (5.343, 0.42, None),
        (7.846, 2.2, (1.4971, 81.6)),
        (-47.001, 0.0, None),
        (INF, d20, None),  # 20
        (-26.975, 0.4, (1.7725, 49.6)),
        (6.416, 1.35, (1.69895, 30.1)),
        (25.915, d23, None),
        (20.007, 2.9, (1.83481, 42.7)),
        (-14.903, 0.4, (1.92286, 18.9)),  # 25
        (-41.483, d26, None),
        (INF, 1.0, (1.51633, 64.1)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9335528B2/example-1")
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

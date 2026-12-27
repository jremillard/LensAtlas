"""US8462442B2/embodiment-8: zoom lens, 8 elements, 6.457 to 42.247 mm, f/3.48 to 6. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d3, d7, d13, d15, d17
    1: (6.4574, 3.48441, 33.6859, 0.5, 16.3104, 3.9153, 6.1642, 0.497335),
    2: (16.4608, 4.02826, None, 10.648, 5.0694, 4.5004, 8.6099, 0.538244),
    3: (42.2472, 6.00338, None, 18.2636, 1.45, 18.5216, 2.6566, 0.503387),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -8.74359e-06, 1.89171e-06, -3.03762e-08, 2.2923e-10),
    5: (-2.22889, 1.1513e-03, -6.7293e-06, 1.43705e-07, 1.84035e-09),
    9: (-0.326605, -5.392e-05, 2.26478e-05, -6.40369e-06, 6.2239e-07),
    14: (0.0, 4.98088e-05, 5.35934e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (22.31477, 0.7, (2.00069, 25.5)),  # 1
        (15.00954, 3.0, (1.7725, 49.6)),
        (134.0089, d3, None),
        (-74.12426, 0.95, (1.85976, 40.6)),
        (5.74093, 1.4746, None),  # 5
        (8.22686, 1.7, (2.14422, 17.5)),
        (12.83109, d7, None),
        (INF, 0.0, None),  # 8: stop
        (4.91431, 2.6, (1.80139, 45.4)),
        (12.75399, 0.5, (1.92286, 20.9)),  # 10
        (4.33893, 0.5, None),
        (11.87953, 1.5, (1.8042, 46.5)),
        (-41.92985, d13, None),
        (18.4742, 1.7, (1.8061, 40.7)),
        (-157.5394, d15, None),  # 15
        (INF, 1.0, (1.5168, 64.2)),
        (INF, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8462442B2/embodiment-8")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

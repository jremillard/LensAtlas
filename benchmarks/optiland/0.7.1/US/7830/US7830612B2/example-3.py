"""US7830612B2/example-3: zoom lens, 15 elements, 5.15 to 99.1 mm, f/2.87 to 5.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d14, d21, d24, d27
    1: (5.15, 2.87, 36.78, 0.9, 24.11, 10.39, 1.0, 4.4, 7.81),
    2: (20.27, 3.83, 10.75, 24.02, 5.11, 3.54, 3.39, 5.98, 15.48),
    3: (99.1, 5.48, 2.22, 47.08, 1.74, 1.01, 11.83, 12.66, 7.66),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.322611, -1.03271e-04, -6.77678e-07, 5.18752e-08, -2.45955e-09),
}  # fmt: skip


def rows(d5, d13, d14, d21, d24, d27):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (77.859, 1.9, (1.8061, 33.3)),  # 1
        (38.162, 5.5, (1.497, 81.5)),
        (5579.689, 0.2, None),
        (39.435, 4.3, (1.60311, 60.6)),
        (193.345, d5, None),  # 5
        (46.636, 1.0, (1.83481, 42.7)),
        (10.369, 2.7, None),
        (24.826, 0.85, (1.7725, 49.6)),
        (9.988, 3.6, None),
        (-22.515, 0.8, (1.83481, 42.7)),  # 10
        (-340.954, 0.12, None),
        (21.755, 2.25, (1.92286, 18.9)),
        (923.134, d13, None),
        (INF, d14, None),  # 14: stop
        (11.916, 3.45, (1.58313, 59.4)),  # 15
        (-84.373, 2.8, None),
        (42.19, 1.15, (1.60342, 38)),
        (13.01, 0.3, None),
        (22.098, 0.8, (2.0033, 28.3)),
        (8.458, 2.15, (1.71999, 50.2)),  # 20
        (-44.763, d21, None),
        (63.02, 1.0, (1.76182, 26.5)),
        (58.335, 0.6, (1.60311, 60.6)),
        (18.0, d24, None),
        (20.91, 4.0, (1.7725, 49.6)),  # 25
        (-10.871, 0.6, (1.8061, 33.3)),
        (-48.531, d27, None),
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 2.15, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7830612B2/example-3")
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
    # From surface 27, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[26:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

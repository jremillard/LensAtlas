"""US7830613B2/example-3: zoom lens, 8 elements, 5.06 to 34.24 mm, f/3.17 to 6.11. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d14, d16
    1: (5.06, 3.17, 40.555, 0.25, 10.8, 5.56, 2.0),
    2: (12.86, 4.03, None, 6.12, 3.76, 5.93, 5.63),
    3: (34.24, 6.11, None, 11.0, 0.6, 17.16, 4.28),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (93.493, -1.62861e-03, 1.21652e-04, -3.51498e-06, 0.0),
    7: (0.0, -2.01098e-03, 1.23307e-04, -4.96995e-06, 1.81378e-08),
    11: (-0.84, 5.07059e-04, -2.84461e-05, 0.0, 0.0),
    12: (0.0, 7.51952e-06, -2.4897e-05, 0.0, 0.0),
    14: (-0.756, 3.57507e-03, 1.87747e-04, 4.40623e-05, 0.0),
    15: (0.0, -3.33826e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d14, d16):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (19.18, 0.9, (1.84666, 23.78)),  # 1
        (11.93, 3.17, (1.804, 46.57)),
        (134.442, d3, None),
        (71.138, 0.8, (1.883, 40.76)),
        (4.506, 2.35, None),  # 5
        (-40.694, 0.5, (1.7432, 49.34)),
        (14.333, 0.1, None),
        (11.089, 1.31, (1.92286, 18.9)),
        (143.834, d9, None),
        (INF, -0.3, None),  # 10: stop
        (3.95, 1.87, (1.497, 81.61)),
        (-14.607, 0.1, None),
        (6.677, 1.5, (2.10225, 16.8)),
        (3.941, d14, None),
        (10.0, 1.64, (1.52542, 55.78)),  # 15
        (98.516, d16, None),
        (INF, 0.5, (1.54771, 62.84)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7830613B2/example-3")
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
    # From surface 16, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[15:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

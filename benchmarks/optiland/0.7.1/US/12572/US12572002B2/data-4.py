"""US12572002B2/data-4: zoom lens, 21 elements, 24.72 to 200 mm, f/4.12 to 6.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d24, d37
    1: (24.72, 4.12, 37.55, 1.31, 22.18, 8.72, 14.77),
    2: (70.34, 5.66, 17.1, 27.34, 10.46, 3.99, 40.58),
    3: (200.0, 6.41, 6.17, 54.98, 2.35, 1.5, 55.81),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    25: (0.0, -5.38146e-06, -1.99278e-07, 1.59495e-09, -1.74446e-11, 5.35029e-14),
    26: (0.0, 2.56829e-05, -1.8811e-07, 8.93504e-10, -9.70722e-12, 2.66029e-14),
}  # fmt: skip


def rows(d5, d13, d24, d37):
    """Surfaces 1 to 37: radius, thickness, (index, Abbe number)."""
    return [
        (128.115, 1.85, (1.90366, 31.3)),  # 1
        (67.85, 8.48, (1.497, 81.5)),
        (-848.648, 0.15, None),
        (69.496, 6.47, (1.618, 63.4)),
        (734.01, d5, None),  # 5
        (226.907, 1.28, (1.8515, 40.8)),
        (20.526, 4.75, None),
        (-55.725, 1.09, (1.8515, 40.8)),
        (45.678, 0.47, None),
        (35.586, 4.47, (1.92286, 20.9)),  # 10
        (-62.908, 0.83, None),
        (-32.549, 1.03, (1.7725, 49.6)),
        (905.3, d13, None),
        (INF, 0.35, None),  # 14: stop
        (27.258, 2.94, (1.76182, 26.5)),  # 15
        (-610.228, 0.15, None),
        (19.523, 3.46, (1.58144, 40.8)),
        (-2584.417, 0.82, (2.001, 29.1)),
        (20.598, 3.14, None),
        (35.168, 0.8, (2.00069, 25.5)),  # 20
        (18.654, 4.41, (1.72, 43.7)),
        (-62.705, 2.28, None),
        (-25.704, 0.8, (2.001, 29.1)),
        (-155.056, d24, None),
        (46.862, 2.35, (1.5311, 55.9)),  # 25
        (236.522, 1.47, None),
        (-170.78, 1.25, (1.85478, 24.8)),
        (168.818, 5.25, (1.59282, 68.6)),
        (-26.654, 0.15, None),
        (45.782, 5.87, (1.497, 81.5)),  # 30
        (-44.943, 3.73, None),
        (93.76, 1.77, (1.80518, 25.4)),
        (295.34, 1.1, (1.63854, 55.4)),
        (23.67, 15.54, None),
        (-49.488, 1.28, (1.83481, 42.7)),  # 35
        (46.339, 5.24, (1.84666, 23.8)),
        (-108.89, d37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12572002B2/data-4")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

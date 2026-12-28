"""US8976271B2/example-1: zoom lens, 14 elements, 3.86 to 215 mm, f/2.87 to 7.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d14, d20, d23, d26
    1: (3.86, 2.87, 40.81, 0.78, 31.87, 19.63, 2.16, 5.84, 8.05),
    2: (10.55, 4.0, 20.17, 12.45, 8.46, 14.65, 1.7, 12.92, 13.16),
    3: (78.7, 6.0, 2.82, 57.11, 4.52, 2.19, 4.11, 10.83, 26.79),
    4: (215.0, 7.07, 0.95, 66.09, 1.5, 1.5, 4.45, 32.8, 7.99),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-2.43594, 7.98678e-05, -2.91092e-07, 5.25522e-09, -3.88944e-11),
    16: (-18956000000.0, 2.31285e-05, 2.2854e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d14, d20, d23, d26):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (108.138, 1.8, (1.72047, 34.7)),  # 1
        (46.882, 5.4, (1.497, 81.5)),
        (-948.171, 0.18, None),
        (51.472, 3.98, (1.59282, 68.6)),
        (280.538, d5, None),  # 5
        (142.905, 0.95, (1.883, 40.8)),
        (9.034, 3.87, None),
        (416.426, 0.8, (1.804, 46.6)),
        (19.874, 1.93, None),
        (-96.523, 0.7, (1.804, 46.6)),  # 10
        (62.894, 0.2, None),
        (19.599, 1.99, (1.94595, 18)),
        (111.949, d13, None),
        (INF, d14, None),  # 14: stop
        (12.947, 3.32, (1.55332, 71.7)),  # 15
        (-54226.283, 0.2, None),
        (13.679, 2.52, (1.43875, 94.9)),
        (-123.194, 0.33, None),
        (17.754, 0.6, (1.834, 37.2)),
        (9.366, d20, None),  # 20
        (21.048, 0.7, (1.90366, 31.3)),
        (9.01, 2.66, (1.58144, 40.8)),
        (60.714, d23, None),
        (21.195, 2.14, (1.497, 81.5)),
        (-53.651, 0.6, (2.00069, 25.5)),  # 25
        (-104.874, d26, None),
        (INF, 0.3, (1.51633, 64.1)),
        (INF, 0.47, None),
        (INF, 0.5, (1.51633, 64.1)),
        (INF, 0.52, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8976271B2/example-1")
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

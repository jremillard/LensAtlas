"""US10969564B2/data-2: zoom lens, 13 elements, 9.06 to 42.7 mm, f/1.85 to 2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d3, d11, d12, d18, d20, d22, d26
    1: (9.06, 1.85, 35.52, 0.7, 9.67, 6.14, 5.95, 4.27, 2.57, 2.46),
    2: (20.04, 2.54, 20.7, 7.15, 0.46, 5.05, 4.83, 6.88, 4.27, 6.54),
    3: (42.7, 2.88, 10.47, 16.68, 0.45, 0.45, 1.0, 13.39, 7.62, 3.61),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -4.65934e-06, 4.38122e-08, -6.81216e-09, -2.18082e-11),
    7: (0.0, -9.12074e-06, 1.49732e-07, -5.99692e-09, -8.4947e-11),
    13: (0.0, -4.111e-05, 1.81977e-07, 1.0365e-09, 1.88368e-11),
    14: (0.0, 2.16197e-05, 7.33267e-08, 3.42534e-09, 0.0),
    21: (0.0, -2.60024e-05, -2.2212e-07, 4.76418e-10, -1.80435e-11),
    25: (0.0, -4.90844e-05, 2.8181e-07, 1.83805e-10, -8.25789e-12),
}  # fmt: skip


def rows(d3, d11, d12, d18, d20, d22, d26):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (30.71, 0.85, (1.95906, 17.5)),  # 1
        (20.927, 4.38, (1.83481, 42.7)),
        (209.495, d3, None),
        (114.307, 0.6, (1.804, 46.6)),
        (10.031, 3.68, None),  # 5
        (-49.811, 0.5, (1.85135, 40.1)),
        (38.37, 0.05, None),
        (22.886, 1.74, (1.95906, 17.5)),
        (-109.634, 0.82, None),
        (-21.9, 0.4, (1.83481, 42.7)),  # 10
        (INF, d11, None),
        (INF, d12, None),  # 12: stop
        (15.517, 2.31, (1.76802, 49.2)),
        (-66.096, 0.1, None),
        (13.213, 2.3, (1.883, 40.8)),  # 15
        (-267.189, 0.4, (1.85478, 24.8)),
        (9.452, 2.22, None),
        (INF, d18, None),
        (19.414, 2.15, (1.59282, 68.6)),
        (-388.457, d20, None),  # 20
        (36.272, 1.58, (1.55332, 71.7)),
        (-101.493, d22, None),
        (-19.241, 0.5, (1.80518, 25.4)),
        (69.918, 0.05, None),
        (16.052, 2.87, (1.85135, 40.1)),  # 25
        (85.135, d26, None),
        (INF, 1.2, (1.51633, 64.1)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10969564B2/data-2")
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

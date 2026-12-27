"""US8908273B2/example-3: zoom lens, 18 elements, 16.48 to 33.95 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d9, d12, d14, d22, d31
    1: (16.48, 2.884, 54.0, 26.94, 4.95, 3.17, 12.5, 38.46339),
    2: (24.0, 2.884, None, 11.02, 5.4, 6.96, 5.73, 48.801468),
    3: (33.95, 2.884, None, 1.61, 5.76, 10.01, 0.15, 63.798148),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -3.243e-06, 3.427e-09, -2.701e-12, -3.037e-15, 3.682e-18),
    2: (-0.788, 7.194e-06, -2.832e-09, 9.233e-11, 0.0, 0.0),
    7: (-32.468, 9.425e-06, -3.037e-08, 3.487e-11, 0.0, 0.0),
    20: (-0.414, 1.313e-07, 9.955e-10, -9.031e-14, 7.838e-15, 0.0),
    31: (4.145, 1.073e-05, 8.287e-09, -3.717e-12, 1.076e-13, 4.038e-18),
}  # fmt: skip


def rows(d9, d12, d14, d22, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (52.973, 3.0, (1.7669, 46.85)),  # 1
        (14.85, 12.6, None),
        (-119.014, 1.55, (1.883, 40.76)),
        (136.109, 2.48, None),
        (-97.824, 1.5, (1.57965, 55.96)),  # 5
        (79.989, 0.2, (1.55389, 38.09)),
        (72.446, 1.0, None),
        (64.497, 5.09, (1.69974, 28.3)),
        (-87.132, d9, None),
        (58.371, 1.05, (1.84666, 23.78)),  # 10
        (26.261, 5.08, (1.61508, 43.13)),
        (-102.896, d12, None),
        (45.706, 4.82, (1.5545, 50.9)),
        (-86.359, d14, None),
        (INF, 1.71, None),  # 15: stop
        (-104.348, 2.45, (1.83374, 24.06)),
        (-35.279, 1.0, (1.87668, 36.4)),
        (49.535, 4.55, None),
        (-28.181, 0.8, (1.883, 40.76)),
        (-73.586, 0.15, None),  # 20
        (142.004, 4.14, (1.84666, 23.78)),
        (-52.132, d22, None),
        (32.791, 8.24, (1.49782, 82.51)),
        (-35.532, 1.1, (1.84809, 41.65)),
        (1291.165, 0.05, None),  # 25
        (50.902, 6.05, (1.49782, 82.51)),
        (-55.654, 0.15, None),
        (48.297, 1.1, (1.883, 40.76)),
        (20.801, 11.8, (1.49782, 82.51)),
        (-41.073, 1.6, (1.883, 40.76)),  # 30
        (-102.841, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8908273B2/example-3")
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

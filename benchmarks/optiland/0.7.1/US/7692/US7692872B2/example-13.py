"""US7692872B2/example-13: zoom lens, 9 elements, 5.17 to 48.96 mm, f/3.25 to 5.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d3, d8, d14, d16
    1: (5.17, 3.25, 40.735, 0.24, 15.78, 3.94, 3.63),
    2: (8.82, 4.05, 24.12, 3.43, 11.3, 7.76, 3.6),
    3: (15.82, 4.78, 13.735, 8.43, 7.94, 11.25, 3.88),
    4: (28.03, 5.48, 7.955, 12.76, 5.21, 14.64, 3.7),
    5: (48.96, 5.98, 4.61, 16.12, 1.8, 16.72, 3.29),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 5.08364e-06, 3.41144e-08, -5.88576e-10, 2.81863e-12),
    4: (9.661, -4.478e-05, -1.20108e-07, 1.58391e-08, -1.44111e-10),
    5: (0.487, 4.93916e-05, 3.80336e-06, -9.83565e-08, -5.00988e-09),
    8: (-1.646, -4.0495e-04, -5.36331e-06, 3.14517e-07, -1.26534e-08),
    10: (1.102, -1.16204e-03, -2.33075e-05, -2.85193e-06, 2.2237e-08),
    11: (-6.79, 6.43645e-04, 3.76891e-05, -4.47964e-06, 7.00385e-07),
    15: (0.0, 1.49732e-05, -1.23528e-08, 0.0, 0.0),
    16: (0.0, 6.96782e-05, -2.35661e-06, 4.80141e-08, 0.0),
}  # fmt: skip


def rows(d3, d8, d14, d16):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (22.545, 0.8, (2.0017, 20.64)),  # 1
        (16.271, 3.62, (1.7725, 49.6)),
        (-1866.195, d3, None),
        (336.502, 0.8, (1.85135, 40.1)),
        (6.696, 2.45, None),  # 5
        (-538.834, 2.11, (2.0017, 20.64)),
        (-12.049, 0.7, (1.83481, 42.71)),
        (34.337, d8, None),
        (INF, 0.3, None),  # 9: stop
        (5.566, 2.38, (1.6935, 53.21)),  # 10
        (-20.592, 0.24, None),
        (5.325, 1.46, (1.497, 81.54)),
        (26.066, 0.49, (2.0033, 28.27)),
        (3.61, d14, None),
        (113.721, 2.63, (1.83215, 52.64)),  # 15
        (-12.883, d16, None),
        (INF, 0.4, (1.54771, 62.84)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.4, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7692872B2/example-13")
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
    # From surface 16, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[15:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

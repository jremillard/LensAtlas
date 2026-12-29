"""US9939621B2/table-15: zoom lens, 9 elements, 10.2 to 29.4 mm, f/3.6 to 6.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d18
    1: (10.2, 3.6, 38.8, 17.84, 1.61, 6.5, 12.589244),
    2: (19.99, None, None, 5.24, 7.63, 9.11, 12.575102),
    3: (29.4, 6.35, 15.6, 1.15, 12.53, 12.31, 12.588219),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -1.642e-04, -1.853e-07, -1.249e-08, -2.299e-10),
    7: (0.0, -1.148e-04, 9.544e-07, -2.877e-08, -5.249e-10),
    16: (0.0, -2.139e-05, 1.247e-06, -5.518e-08, 0.0),
    18: (0.0, 4.282e-05, -1.969e-06, 1.391e-08, -3.253e-11),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (65.074, 1.0, (1.7678, 49.7)),  # 1
        (10.582, 2.22, None),
        (21.472, 1.0, (1.7766, 48.7)),
        (9.015, 0.6, None),
        (11.386, 2.67, (2.0006, 25.5)),  # 5
        (22.956, d6, None),
        (15.422, 1.2, (1.4978, 82.6)),
        (-460.71, 1.48, None),
        (9.744, 0.6, (1.8081, 22.7)),
        (6.869, 1.2, (1.883, 40.8)),  # 10
        (7.816, 2.11, None),
        (INF, 1.5, None),  # 12: stop
        (14.686, 1.63, (1.4978, 82.6)),
        (-19.11, d14, None),
        (10.782, 0.8, (1.6908, 36.5)),  # 15
        (7.017, d16, None),
        (INF, 2.5, (1.7007, 56.3)),
        (-28.026, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9939621B2/table-15")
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
    lens = build(table, focal / (f_number or 4), angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))

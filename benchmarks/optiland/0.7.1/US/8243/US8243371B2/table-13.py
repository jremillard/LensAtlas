"""US8243371B2/table-13: zoom lens, 11 elements, 3.6 to 72 mm, f/3.1 to 6.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d12, d18, d22, d26
    1: (3.6, 3.1, 42.1, 0.42, 12.454, 2.5, 2.483, 0.512058),
    2: (20.0, 5.3, 8.1, 15.176, 4.451, 9.67, 5.55, 0.514924),
    3: (72.0, 6.1, 2.3, 24.018, 0.895, 13.979, 1.8, 0.52497),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -1.517e-03, -3.547e-05, -5.185e-06, 0.0),
    12: (0.0, -1.097e-03, -3.62e-05, -3.924e-06, 0.0),
    14: (-1.0, -1.976e-04, 1.778e-04, -1.979e-05, 0.0),
    15: (0.0, 5.374e-04, 2.021e-04, -2.6e-05, 0.0),
    19: (0.0, 5.959e-04, 1.237e-04, -4.908e-06, 0.0),
    20: (0.0, 3.829e-03, -2.139e-04, 8.703e-06, -2.327e-07),
    21: (0.0, 2.736e-03, -2.646e-04, 5.801e-06, 0.0),
    22: (0.0, 1.607e-03, -3.303e-04, 1.924e-05, 0.0),
}  # fmt: skip


def rows(d6, d12, d18, d22, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (30.187, 0.78, (2.001, 29.1)),  # 1
        (19.923, 0.509, None),
        (24.518, 1.902, (1.4586, 90.2)),
        (114.018, 0.1, None),
        (19.652, 2.349, (1.59282, 68.6)),  # 5
        (INF, d6, None),
        (51.806, 0.55, (1.883, 40.8)),
        (6.191, 1.782, None),
        (-17.128, 0.55, (1.7725, 49.6)),
        (5.991, 0.1, None),  # 10
        (5.343, 1.2, (2.00178, 19.3)),
        (13.27, d12, None),
        (INF, 0.6, None),  # 13: stop
        (3.906, 1.36, (1.497, 81.6)),
        (-10.199, 0.1, None),  # 15
        (3.388, 1.187, (1.48749, 70.4)),
        (6.445, 0.5, (1.90366, 31.3)),
        (2.362, d18, None),
        (33.979, 2.061, (1.54358, 55.7)),
        (-6.373, 0.05, None),  # 20
        (-14.471, 0.55, (1.6355, 23.9)),
        (-119.14, d22, None),
        (INF, 0.3, (1.5168, 64.2)),
        (INF, 0.64, None),
        (INF, 0.5, (1.5168, 64.2)),  # 25
        (INF, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8243371B2/table-13")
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

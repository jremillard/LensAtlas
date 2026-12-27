"""US12769096B2/example-4: zoom lens, 19 elements, 18.54 to 52.02 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d22, d27, d31
    1: (18.54, 4.1, 33.06, 1.77, 15.99, 8.91, 0.94, 18.59),
    2: (28.08, 4.1, None, 8.62, 9.15, 6.25, 5.57, 16.62),
    3: (52.02, 4.1, None, 15.46, 2.31, 1.5, 14.63, 12.31),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    17: (0.0, -8.29802e-05, -1.4457e-07, -1.37689e-09, 1.18506e-10, 0.0),
    18: (0.0, -6.29971e-05, 5.51771e-08, -1.54404e-09, 1.16279e-10, 0.0),
    23: (0.0, -4.12727e-05, 1.28381e-08, 1.06216e-09, -6.82156e-12, 0.0),
    27: (0.0, 2.67715e-05, 5.01729e-09, 4.74863e-10, 1.6125e-12, -1.69264e-14),
}  # fmt: skip


def rows(d5, d12, d22, d27, d31):
    """Surfaces 1 to 35: radius, thickness, (index, Abbe number)."""
    return [
        (47.238, 1.5, (1.94593, 18)),  # 1
        (38.273, 11.17, (1.5229, 77.3)),
        (113.206, 0.16, None),
        (41.159, 6.82, (1.68323, 58.3)),
        (137.188, d5, None),  # 5
        (88.705, 0.54, (1.883, 40.8)),
        (13.931, 7.01, None),
        (-72.031, 0.5, (1.50714, 79.8)),
        (13.174, 3.48, (1.85045, 23.9)),
        (58.614, 4.27, None),  # 10
        (-22.106, 0.5, (1.71878, 55.5)),
        (35.974, d12, None),
        (INF, 0.5, None),  # 13: stop
        (15.376, 0.95, (1.74392, 52.9)),
        (11.785, 3.99, (1.52498, 76.2)),  # 15
        (-133.417, 0.46, None),
        (50.446, 2.07, (1.58313, 59.4)),
        (-258.104, 0.15, None),
        (-66.55, 1.0, (2.00069, 25.5)),
        (-59.41, 0.5, None),  # 20
        (39.258, 0.7, (1.54072, 47.2)),
        (22.245, d22, None),
        (41.016, 5.13, (1.497, 81.5)),
        (-10.563, 0.98, (1.874, 35.3)),
        (-30.758, 0.91, None),  # 25
        (96.388, 5.76, (1.58313, 59.4)),
        (-15.98, d27, None),
        (-292.3, 1.62, (1.94594, 18)),
        (-40.135, 0.27, None),
        (-30.784, 0.75, (1.883, 40.8)),  # 30
        (22.904, d31, None),
        (74.108, 6.52, (1.60203, 66.7)),
        (-29.576, 0.15, None),
        (-69.016, 1.2, (1.89286, 20.4)),
        (-127.838, 14.72, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12769096B2/example-4")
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

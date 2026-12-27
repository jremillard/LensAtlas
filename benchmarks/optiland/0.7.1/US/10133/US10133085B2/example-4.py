"""US10133085B2/example-4: zoom lens, 15 elements, 11.865 to 92.797 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d11, d13, d14, d21, d28
    1: (11.865, 4.1, 43.0, 0.7, 3.974, 21.681, 15.967, 0.9, 15.033737),
    2: (32.579, 4.1, None, 22.674, 4.357, 9.403, 5.0, 13.772, 15.126341),
    3: (92.797, 4.1, None, 48.654, 6.163, 2.333, 1.3, 30.652, 15.262992),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -7.0773e-06, 7.8081e-09, 1.9471e-10, -1.2393e-12, 2.435e-15),
    7: (0.0, -4.3159e-05, -2.2982e-08, -4.7731e-09, 5.0846e-11, -2.9867e-13),
    12: (0.0, 1.2716e-05, 1.0413e-07, 3.1045e-10, -1.6671e-11, 1.4128e-13),
    13: (0.0, 1.1189e-06, 1.007e-07, -6.7178e-10, -4.0044e-12, 5.8055e-14),
    15: (0.0, -2.75e-05, 4.1983e-08, -2.35e-10, 6.5686e-13, 0.0),
    16: (0.0, 2.507e-05, -3.9727e-10, 9.4425e-12, 1.7328e-13, 0.0),
    21: (0.0, 3e-06, 0.0, 0.0, 0.0, 0.0),
    22: (0.0, 2.9759e-06, 2.0483e-09, 4.8773e-11, 0.0, 0.0),
    25: (0.0, 3.9357e-06, -4.0017e-09, 3.9089e-12, 4.0839e-13, 1.8703e-15),
    26: (0.0, 3.8081e-05, -4.7568e-08, 3.6695e-11, 1.1185e-12, 0.0),
}  # fmt: skip


def rows(d5, d11, d13, d14, d21, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (69.248, 1.8, (2.0033, 28.27)),  # 1
        (52.789, 7.5, (1.53775, 74.7)),
        (200.0, 0.1, None),
        (57.884, 5.214, (1.53775, 74.7)),
        (170.0, d5, None),  # 5
        (119.294, 1.4, (1.88202, 37.22)),
        (12.115, 8.0, None),
        (-29.183, 1.1, (1.59282, 68.63)),
        (461.667, 0.1, None),
        (43.964, 3.909, (1.85478, 24.8)),  # 10
        (-38.517, d11, None),
        (-21.0, 0.9, (1.53775, 74.7)),
        (436.011, d13, None),
        (INF, d14, None),  # 14: stop
        (20.0, 6.196, (1.59201, 67.02)),  # 15
        (-34.217, 0.1, None),
        (122.976, 6.064, (1.53775, 74.7)),
        (-42.576, 0.1, None),
        (-80.617, 0.8, (1.91082, 35.25)),
        (16.371, 8.248, (1.48749, 70.23)),  # 20
        (-24.0, d21, None),
        (-303.081, 0.8, (1.76802, 49.24)),
        (15.847, 2.1, (1.8081, 22.76)),
        (26.006, 13.081, None),
        (22.916, 9.8, (1.497, 81.54)),  # 25
        (-22.681, 0.701, None),
        (-32.933, 1.523, (1.91082, 35.25)),
        (-107.492, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10133085B2/example-4")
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

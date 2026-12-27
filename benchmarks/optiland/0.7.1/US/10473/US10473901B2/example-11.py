"""US10473901B2/example-11: zoom lens, 20 elements, 24.77 to 67.85 mm, f/2.9 to 2.91. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d7, d18, d27, d34, d37
    1: (24.77, 2.9, 42.2, 48.868, 0.8, 20.646, 1.574, 43.417),
    2: (47.53, 2.9, None, 12.444, 16.872, 10.368, 11.401, 43.503),
    3: (67.85, 2.91, None, 1.8, 28.207, 1.9, 21.26, 43.67),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.0597, 2.62042e-06, 7.82559e-10, 9.78767e-14, 4.33213e-16),
    10: (-0.4718, 6.32647e-08, 1.88164e-10, 0.0, 0.0),
    24: (-7.7485, 4.82591e-07, 2.86667e-10, 0.0, 0.0),
    34: (-17.7545, 1.36811e-06, 3.39381e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d18, d27, d34, d37):
    """Surfaces 1 to 37: radius, thickness, (index, Abbe number)."""
    return [
        (169.82392, 2.88, (1.74389, 49.5)),  # 1
        (28.0, 13.823, None),
        (-277.92141, 2.1, (1.6968, 55.5)),
        (89.4813, 0.972, None),
        (57.5313, 5.977, (1.90366, 31.3)),  # 5
        (288.2472, 2.0, (1.60311, 60.7)),
        (89.16103, d7, None),
        (97.98839, 2.906, (1.62041, 60.3)),
        (988.16122, 0.87, None),
        (52.75776, 3.799, (1.6968, 55.5)),  # 10
        (185.81817, 3.941, None),
        (244.48174, 1.45, (1.74077, 27.7)),
        (42.81836, 2.225, None),
        (81.99098, 3.91, (1.741, 52.8)),
        (-359.52152, 7.185, None),  # 15
        (56.22525, 1.45, (1.85, 25.5)),
        (41.20061, 6.609, (1.755, 52.3)),
        (-333.94984, d18, None),
        (INF, 1.488, None),  # 19: stop
        (-133.09742, 1.2, (1.816, 46.6)),  # 20
        (40.8039, 0.998, None),
        (48.84393, 2.545, (1.902, 25.3)),
        (197.19167, 1.827, None),
        (-159.18908, 1.2, (1.7, 55)),
        (46.35402, 0.845, None),  # 25
        (47.53111, 2.169, (1.902, 25.3)),
        (92.34748, d27, None),
        (59.48521, 4.431, (1.59319, 67.9)),
        (-192.71174, 0.1, None),
        (-6013.3341, 3.364, (1.59319, 67.9)),  # 30
        (-71.43167, 0.2, None),
        (5300.1403, 1.404, (1.90366, 31.3)),
        (31.44019, 7.197, (1.59319, 67.9)),
        (-117.32485, d34, None),
        (57.67894, 3.814, (1.7, 56)),  # 35
        (263.45851, 0.763, (1.7725, 49.6)),
        (84.0, d37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10473901B2/example-11")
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
